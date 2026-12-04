"use client";

import { FormEvent, KeyboardEvent, MouseEvent, useEffect, useRef, useState } from "react";
import Markdown, { Components } from "react-markdown";
import { Activity, Step } from "./activity";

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
  trace?: Step[];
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
  classic: "Searching the five acts and writing an answer. This takes about 25 seconds.",
  hybrid: "Searching the five acts, looking up missing provisions and writing an answer. This takes about 45 seconds.",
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

// The indexed texts. Same as corpus.md.
const ACTS = [
  { name: "AI Act", reference: "Regulation (EU) 2024/1689", version: "Consolidated, 27 July 2026" },
  { name: "GDPR", reference: "Regulation (EU) 2016/679", version: "Consolidated, 4 May 2016" },
  { name: "DORA", reference: "Regulation (EU) 2022/2554", version: "As published, 27 December 2022" },
  { name: "NIS2", reference: "Directive (EU) 2022/2555", version: "As published, 27 December 2022" },
  { name: "Data Act", reference: "Regulation (EU) 2023/2854", version: "As published, 22 December 2023" },
];

const REPO = "https://github.com/gautamdhameja/regready";
const PANEL_KEY = "regready-activity";

// The regready mark: two lowercase r's, side by side, in a box. Same drawing
// as app/icon.svg, the favicon.
function Mark() {
  return (
    <svg className="mark" viewBox="0 0 32 32" aria-hidden="true">
      <rect width="32" height="32" rx="7" fill="#1f3a93" />
      <path
        d="M9.5 23V11.5M9.5 15.5C9.5 12.8 11.3 11.5 14 11.5M18.5 23V11.5M18.5 15.5C18.5 12.8 20.3 11.5 23 11.5"
        fill="none"
        stroke="#fff"
        strokeWidth="2.6"
        strokeLinecap="round"
      />
    </svg>
  );
}

// The theme switch. It starts from the theme on screen: the one chosen
// earlier (set on <html> by the script in layout.tsx) or the system's.
const THEME_KEY = "regready-theme";
type Theme = "light" | "dark";

function shownTheme(): Theme {
  const chosen = document.documentElement.dataset.theme;
  if (chosen === "light" || chosen === "dark") return chosen;
  return matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
}

function ThemeSwitch() {
  const [theme, setTheme] = useState<Theme | null>(null);
  useEffect(() => setTheme(shownTheme()), []);
  if (!theme) return null;
  const next: Theme = theme === "dark" ? "light" : "dark";
  function toggle() {
    document.documentElement.dataset.theme = next;
    try {
      localStorage.setItem(THEME_KEY, next);
    } catch {}
    setTheme(next);
  }
  return (
    <button
      type="button"
      className="theme"
      onClick={toggle}
      aria-label={`Switch to ${next} mode`}
      title={`Switch to ${next} mode`}
    >
      {theme === "dark" ? (
        // Sun: shown in dark mode, switches to light.
        <svg
          viewBox="0 0 20 20"
          aria-hidden="true"
          fill="none"
          stroke="currentColor"
          strokeWidth="1.6"
          strokeLinecap="round"
        >
          <circle cx="10" cy="10" r="3.5" />
          <path d="M10 1.5v2M10 16.5v2M1.5 10h2M16.5 10h2M4 4l1.4 1.4M14.6 14.6 16 16M4 16l1.4-1.4M14.6 5.4 16 4" />
        </svg>
      ) : (
        // Moon: shown in light mode, switches to dark.
        <svg
          viewBox="0 0 20 20"
          aria-hidden="true"
          fill="none"
          stroke="currentColor"
          strokeWidth="1.6"
          strokeLinejoin="round"
        >
          <path d="M16.5 12.5A7 7 0 0 1 7.5 3.5a7 7 0 1 0 9 9Z" />
        </svg>
      )}
    </button>
  );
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

function Answer({ reply, id, onActivity }: { reply: Reply; id: number; onActivity: () => void }) {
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
        {". "}
        <button type="button" className="link" onClick={onActivity}>
          Show activity
        </button>
      </p>
    </div>
  );
}

export default function Chat() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const box = useRef<HTMLTextAreaElement>(null);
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
  // The activity panel, and the question it shows: the latest one unless
  // one was picked with "Show activity". Whether it is open is remembered
  // in this browser only.
  const [panel, setPanel] = useState(false);
  const [picked, setPicked] = useState<number | null>(null);
  useEffect(() => {
    try {
      setPanel(localStorage.getItem(PANEL_KEY) === "open");
    } catch {}
  }, []);
  function showPanel(open: boolean) {
    setPanel(open);
    try {
      localStorage.setItem(PANEL_KEY, open ? "open" : "closed");
    } catch {}
  }
  const shown = messages.find((m) => m.id === picked) ?? messages.at(-1);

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
    setPicked(null);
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

  // The question box grows with its text, up to the height set in CSS.
  useEffect(() => {
    const el = box.current;
    if (!el) return;
    // Empty, it keeps its one-row height. Measuring then can catch the box
    // before the stylesheet loads, when it is narrow and tall.
    el.style.height = "";
    if (!input) return;
    el.style.height = `${el.scrollHeight}px`;
  }, [input]);

  function submit(event: FormEvent) {
    event.preventDefault();
    ask(input);
  }

  // Enter sends the question. Shift-Enter starts a new line.
  function onKeyDown(event: KeyboardEvent<HTMLTextAreaElement>) {
    if (event.key === "Enter" && !event.shiftKey && !event.nativeEvent.isComposing) {
      event.preventDefault();
      ask(input);
    }
  }

  return (
    <div className={panel ? "page with-panel" : "page"}>
      <header className="bar">
        <div className="bar-inner">
          <a className="brand" href="/" aria-label="regready, start over">
            <Mark />
            <span className="wordmark">regready</span>
          </a>
          <nav aria-label="Site">
            {messages.length > 0 && (
              <button
                type="button"
                className="restart"
                onClick={() => {
                  setMessages([]);
                  setPicked(null);
                }}
                disabled={busy}
              >
                New chat
              </button>
            )}
            <button
              type="button"
              className={panel ? "toggle on" : "toggle"}
              onClick={() => showPanel(!panel)}
              aria-expanded={panel}
              aria-controls="activity"
            >
              Activity
            </button>
            <a href={REPO} target="_blank" rel="noreferrer">
              GitHub
            </a>
            <ThemeSwitch />
          </nav>
        </div>
      </header>

      <main>
        {messages.length === 0 && (
          <section className="intro">
            <h1>Know what EU digital rules ask of your product</h1>
            <p>
              Ask about your product or situation in plain language. Each answer cites the articles it comes from,
              and links to them on EUR-Lex. Each question is answered on its own.
            </p>
            <details className="acts">
              <summary>Five EU regulations, searched in full</summary>
              <table>
                <thead>
                  <tr>
                    <th scope="col">Act</th>
                    <th scope="col">Reference</th>
                    <th scope="col">Text used</th>
                  </tr>
                </thead>
                <tbody>
                  {ACTS.map((act) => (
                    <tr key={act.name}>
                      <th scope="row">{act.name}</th>
                      <td>{act.reference}</td>
                      <td>{act.version}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
              <p>
                The AI Act text includes the 2026 Digital Omnibus amendments. National laws, guidance and court
                rulings are not covered.
              </p>
            </details>
          </section>
        )}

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
              {m.reply && (
                <Answer
                  reply={m.reply}
                  id={m.id}
                  onActivity={() => {
                    setPicked(m.id);
                    showPanel(true);
                  }}
                />
              )}
              {m.error && <p className="notice">{m.error}</p>}
              {!m.reply && !m.error && (
                <p className="meta waiting">{WAIT[m.mode]}</p>
              )}
            </div>
          </article>
        ))}

        <form onSubmit={submit}>
          <div className="composer">
            <textarea
              ref={box}
              rows={1}
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={onKeyDown}
              placeholder="Ask a question"
              aria-label="Question"
            />
            <div className="composer-row">
              <label
                className="switch"
                title="Finds more of what an answer depends on, such as an annex point. Takes about twice as long."
              >
                <input type="checkbox" checked={mode === "hybrid"} onChange={(e) => changeMode(e.target.checked)} />
                <span className="track" aria-hidden="true" />
                Look up missing provisions
                <span className="cost">slower</span>
              </label>
              <button type="submit" className="send" disabled={busy || !input.trim()} aria-label="Ask">
                <svg viewBox="0 0 20 20" aria-hidden="true">
                  <path d="M10 16V4M4.5 9.5 10 4l5.5 5.5" fill="none" stroke="currentColor" strokeWidth="2" />
                </svg>
              </button>
            </div>
          </div>
          <footer>Not legal advice. Answers come from local models and can be wrong: check the cited text.</footer>
        </form>
      </main>

      {panel && (
        <div id="activity">
          <Activity
            key={shown?.id}
            question={shown?.question}
            steps={shown?.reply?.trace}
            waiting={!!shown && !shown.reply && !shown.error}
            error={shown?.error}
            onClose={() => showPanel(false)}
          />
        </div>
      )}
    </div>
  );
}
