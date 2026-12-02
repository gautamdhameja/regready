"use client";

import { FormEvent, MouseEvent, useEffect, useRef, useState } from "react";
import Markdown, { Components } from "react-markdown";

// The response of POST /api/ask. See src/regready/api.py.
type Mode = "classic" | "hybrid";
type Source = { n: number; label: string; text: string; url: string; cited: boolean; looked_up: boolean };
type Reply = {
  abstain: boolean;
  short_answer: string;
  answer: string;
  sources: Source[];
  mode: Mode;
  seconds: number;
};
type Message = { id: number; question: string; mode: Mode; reply?: Reply; error?: string };

// A citation marker: [2], [2(c)(i)], or several provisions in one bracket,
// such as [2(e); 3]. Same as MARKER in src/regready/generate.py.
const CITE = String.raw`\d+(?:\([a-z0-9]+\))*(?:-\([a-z0-9]+\))?`;
const MARKER = new RegExp(String.raw`\[${CITE}(?:[;,] ?${CITE})*\]`, "g");
const ITEM = new RegExp(CITE, "g");

const EXAMPLES = [
  "We had a database leak with customer emails in it. How fast do we have to report it?",
  "We're a bank. Do we report cyber incidents under NIS2 or DORA?",
  "Can our cloud provider still charge us to switch providers in 2027?",
];

// Typical time to answer on an M4 Pro, from the eval runs plus retrieval.
const WAIT: Record<Mode, string> = {
  classic: "Searching the five acts and writing an answer. This takes about 15 seconds.",
  hybrid: "Searching the five acts, looking up missing provisions and writing an answer. This takes about 35 seconds.",
};

// The mode is remembered in this browser only. Storage can be missing or
// blocked, so every access is guarded.
const MODE_KEY = "regready-mode";
function savedMode(): Mode {
  try {
    return localStorage.getItem(MODE_KEY) === "hybrid" ? "hybrid" : "classic";
  } catch {
    return "classic";
  }
}

const UNREACHABLE = "Could not reach the API. Start it with scripts/run-local.sh.";

const sourceId = (id: number, n: number) => `m${id}-s${n}`;

// Turns each cited number into a Markdown link to its source, so the
// Markdown renderer keeps it inside bold text and list items: [2(e); 3]
// becomes \[[2(e)](#...); [3](#...)\]. Numbers that match no source stay as
// text.
function linkMarkers(text: string, sources: Source[], id: number): string {
  return text.replace(MARKER, (marker) => {
    const items = marker.slice(1, -1).replace(ITEM, (item) => {
      const n = parseInt(item, 10);
      return sources.some((s) => s.n === n) ? `[${item}](#${sourceId(id, n)})` : item;
    });
    return `\\[${items}\\]`;
  });
}

// Opens the source's text when its marker is clicked, then lets the browser
// jump to it.
function openSource(event: MouseEvent<HTMLAnchorElement>) {
  const target = document.getElementById(event.currentTarget.hash.slice(1));
  const details = target?.querySelector("details");
  if (details) details.open = true;
}

const components: Components = {
  a: ({ href = "", children }) =>
    href.startsWith("#m") ? (
      <a className="marker" href={href} onClick={openSource}>
        {children}
      </a>
    ) : (
      <a href={href} target="_blank" rel="noreferrer">
        {children}
      </a>
    ),
};

function SourceItem({ source, id }: { source: Source; id: number }) {
  return (
    <li id={sourceId(id, source.n)}>
      <details>
        <summary>
          <span className="number">{source.n}</span>
          <span className="label">{source.label}</span>
          {source.looked_up && <span className="tag">Looked up</span>}
        </summary>
        <blockquote>{source.text}</blockquote>
        <a className="eurlex" href={source.url} target="_blank" rel="noreferrer">
          Read on EUR-Lex
        </a>
      </details>
    </li>
  );
}

function Answer({ reply, id }: { reply: Reply; id: number }) {
  const cited = reply.sources.filter((s) => s.cited);
  const lookedUp = reply.sources.filter((s) => s.looked_up).length;
  const other = reply.sources.filter((s) => !s.cited);
  return (
    <div className="answer">
      {reply.abstain && <p className="notice">The provisions found do not answer this question.</p>}
      <div className="short">
        <Markdown components={components}>{linkMarkers(reply.short_answer, reply.sources, id)}</Markdown>
      </div>
      <div className="full">
        <Markdown components={components}>{linkMarkers(reply.answer, reply.sources, id)}</Markdown>
      </div>
      {cited.length > 0 && (
        <section className="sources" aria-label="Sources">
          <h3>Sources</h3>
          <ol>
            {cited.map((s) => (
              <SourceItem key={s.n} source={s} id={id} />
            ))}
          </ol>
        </section>
      )}
      {other.length > 0 && (
        <details className="other">
          <summary>
            {other.length} more {other.length === 1 ? "provision was" : "provisions were"} retrieved but not cited
          </summary>
          <ol>
            {other.map((s) => (
              <SourceItem key={s.n} source={s} id={id} />
            ))}
          </ol>
        </details>
      )}
      <p className="meta">
        Answered in {reply.seconds} s
        {reply.mode === "hybrid" &&
          (lookedUp > 0
            ? `, after looking up ${lookedUp} more ${lookedUp === 1 ? "provision" : "provisions"}`
            : ", with no provisions looked up")}
      </p>
    </div>
  );
}

export default function Chat() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [busy, setBusy] = useState(false);
  const [mode, setMode] = useState<Mode>("classic");
  useEffect(() => setMode(savedMode()), []);

  function changeMode(hybrid: boolean) {
    const next: Mode = hybrid ? "hybrid" : "classic";
    setMode(next);
    try {
      localStorage.setItem(MODE_KEY, next);
    } catch {}
  }
  const last = useRef<HTMLElement>(null);
  const answered = messages.at(-1)?.reply !== undefined || messages.at(-1)?.error !== undefined;

  // Bring the newest question into view when it is asked, and again when its
  // answer arrives, from the top so the short answer shows first.
  useEffect(() => {
    last.current?.scrollIntoView({ behavior: "smooth", block: "start" });
  }, [messages.length, answered]);

  async function ask(question: string) {
    question = question.trim();
    if (!question || busy) return;
    const id = messages.length;
    setMessages((m) => [...m, { id, question, mode }]);
    setInput("");
    setBusy(true);
    let update: Partial<Message>;
    try {
      const response = await fetch("/api/ask", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question, mode }),
      });
      update = response.ok
        ? { reply: await response.json() }
        : response.status === 502
          ? { error: UNREACHABLE }
          : {
              error: `The API returned an error (${response.status}). If you started it with scripts/run-local.sh, its log is in data/logs/api.log.`,
            };
    } catch {
      update = { error: UNREACHABLE };
    }
    setMessages((m) => m.map((message) => (message.id === id ? { ...message, ...update } : message)));
    setBusy(false);
  }

  function submit(event: FormEvent) {
    event.preventDefault();
    ask(input);
  }

  return (
    <main>
      <header>
        <h1>regready</h1>
        <p>Answers from the AI Act, GDPR, DORA, NIS2 and the Data Act, with the provisions they come from.</p>
      </header>

      {messages.length === 0 && (
        <section className="examples" aria-label="Example questions">
          <p>Ask in your own words, or try one of these:</p>
          <ul>
            {EXAMPLES.map((example) => (
              <li key={example}>
                <button type="button" onClick={() => ask(example)}>
                  {example}
                </button>
              </li>
            ))}
          </ul>
        </section>
      )}

      {messages.map((m) => (
        <article key={m.id} ref={m.id === messages.length - 1 ? last : undefined}>
          <h2 className="question">{m.question}</h2>
          {/* Tells screen readers when the answer arrives. */}
          <div aria-live="polite">
            {m.reply && <Answer reply={m.reply} id={m.id} />}
            {m.error && <p className="notice">{m.error}</p>}
            {!m.reply && !m.error && (
              <p className="meta waiting">{WAIT[m.mode]}</p>
            )}
          </div>
        </article>
      ))}

      <form onSubmit={submit}>
        <div className="field">
          <input
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Ask about your product or situation"
            aria-label="Question"
          />
          <button type="submit" disabled={busy || !input.trim()}>
            Ask
          </button>
        </div>
        <div className="options">
          <label>
            <input type="checkbox" checked={mode === "hybrid"} onChange={(e) => changeMode(e.target.checked)} />
            Look up missing provisions
          </label>
          <span>Finds more of what an answer depends on, such as an annex point. Takes about three times as long.</span>
        </div>
        <p>Each question is answered on its own. This is not legal advice.</p>
      </form>
    </main>
  );
}
