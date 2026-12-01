"use client";

import { FormEvent, ReactNode, useEffect, useRef, useState } from "react";

// The response of POST /api/ask. See src/regready/api.py.
type Source = { n: number; label: string; text: string; url: string; cited: boolean };
type Reply = { abstain: boolean; short_answer: string; answer: string; sources: Source[]; seconds: number };
type Message = { id: number; question: string; reply?: Reply; error?: string };

// [2], or [2(c)(i)] when the model also names a point. Same as MARKER in
// src/regready/generate.py.
const MARKER = /(\[\d+(?:\([a-z0-9]+\))*\])/;

// Turns each marker in the answer into a link to its source below the
// answer. split() with a capture group returns text and markers in turn.
function linkMarkers(answer: string, sources: Source[], id: number): ReactNode[] {
  return answer.split(MARKER).map((part, i) => {
    if (i % 2 === 0) return part;
    const n = parseInt(part.slice(1));
    const source = sources.find((s) => s.n === n);
    if (!source) return part;
    return (
      <a key={i} className="marker" href={`#m${id}-s${n}`} title={source.label}>
        {part}
      </a>
    );
  });
}

function SourceItem({ source, id }: { source: Source; id: number }) {
  return (
    <li id={`m${id}-s${source.n}`}>
      <span className="number">[{source.n}]</span>{" "}
      <a href={source.url} target="_blank" rel="noreferrer">
        {source.label}
      </a>
      <details>
        <summary>Text</summary>
        <p>{source.text}</p>
      </details>
    </li>
  );
}

function Answer({ reply, id }: { reply: Reply; id: number }) {
  const cited = reply.sources.filter((s) => s.cited);
  const other = reply.sources.filter((s) => !s.cited);
  return (
    <div className="answer">
      {reply.abstain && <p className="abstain">The provisions found do not answer this question.</p>}
      <p className="short">{reply.short_answer}</p>
      <p className="full">{linkMarkers(reply.answer, reply.sources, id)}</p>
      {cited.length > 0 && (
        <>
          <h2>Sources</h2>
          <ol className="sources">
            {cited.map((s) => (
              <SourceItem key={s.n} source={s} id={id} />
            ))}
          </ol>
        </>
      )}
      {other.length > 0 && (
        <details className="other">
          <summary>Other retrieved provisions ({other.length})</summary>
          <ol className="sources">
            {other.map((s) => (
              <SourceItem key={s.n} source={s} id={id} />
            ))}
          </ol>
        </details>
      )}
      <p className="meta">{reply.seconds} s</p>
    </div>
  );
}

export default function Chat() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [busy, setBusy] = useState(false);
  const end = useRef<HTMLDivElement>(null);

  useEffect(() => {
    end.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  async function ask(event: FormEvent) {
    event.preventDefault();
    const question = input.trim();
    if (!question || busy) return;
    const id = messages.length;
    setMessages((m) => [...m, { id, question }]);
    setInput("");
    setBusy(true);
    let update: Partial<Message>;
    try {
      const response = await fetch("/api/ask", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question }),
      });
      update = response.ok ? { reply: await response.json() } : { error: `The API returned ${response.status}.` };
    } catch {
      update = { error: "Could not reach the API." };
    }
    setMessages((m) => m.map((message) => (message.id === id ? { ...message, ...update } : message)));
    setBusy(false);
  }

  return (
    <main>
      <header>
        <h1>regready</h1>
        <p>
          Ask about the AI Act, GDPR, DORA, NIS2 or the Data Act. Each question is answered on its own, with
          links to the provisions it cites. This is not legal advice.
        </p>
      </header>

      <section className="messages">
        {messages.map((m) => (
          <article key={m.id}>
            <p className="question">{m.question}</p>
            {m.reply && <Answer reply={m.reply} id={m.id} />}
            {m.error && <p className="error">{m.error}</p>}
            {!m.reply && !m.error && <p className="meta">Searching the provisions and writing an answer…</p>}
          </article>
        ))}
        <div ref={end} />
      </section>

      <form onSubmit={ask}>
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="How fast must we report a data breach?"
          aria-label="Question"
        />
        <button type="submit" disabled={busy || !input.trim()}>
          Ask
        </button>
      </form>
    </main>
  );
}
