// The activity panel: every pipeline step for one question, from the trace
// that POST /api/ask returns. See src/regready/trace.py for the format.

export type Row = { label: string; score?: number; note?: string; text?: string };
export type Section = {
  title: string;
  rows?: Row[];
  text?: string;
  fields?: Record<string, string | number | boolean>;
};
export type Step = { name: string; title: string; seconds: number; summary: string; sections: Section[] };

function RowItem({ row }: { row: Row }) {
  const head = (
    <>
      <span className="row-label">{row.label}</span>
      {row.score !== undefined && <span className="row-score">{row.score.toFixed(3)}</span>}
      {row.note && <span className="row-note">{row.note}</span>}
    </>
  );
  if (!row.text) return <li className="row">{head}</li>;
  return (
    <li className="row">
      <details>
        <summary>{head}</summary>
        <p className="row-text">{row.text}</p>
      </details>
    </li>
  );
}

function SectionView({ section }: { section: Section }) {
  if (section.text !== undefined) {
    return (
      <details className="section">
        <summary>{section.title}</summary>
        <pre>{section.text}</pre>
      </details>
    );
  }
  if (section.fields) {
    return (
      <div className="section">
        <h4>{section.title}</h4>
        <dl>
          {Object.entries(section.fields).map(([name, value]) => (
            <div key={name}>
              <dt>{name}</dt>
              <dd>{String(value)}</dd>
            </div>
          ))}
        </dl>
      </div>
    );
  }
  const rows = section.rows ?? [];
  return (
    <div className="section">
      <h4>{section.title}</h4>
      {rows.length === 0 ? (
        <p className="empty">None</p>
      ) : (
        <ol className="rows">
          {rows.map((row, i) => (
            <RowItem key={i} row={row} />
          ))}
        </ol>
      )}
    </div>
  );
}

function StepView({ step, total }: { step: Step; total: number }) {
  // The bar shows the step's share of the total time.
  const share = total > 0 ? Math.max(step.seconds / total, 0.004) : 0;
  return (
    <li className="step">
      <details>
        <summary>
          <span className="step-title">{step.title}</span>
          <span className="step-time">{step.seconds < 0.1 ? "<0.1" : step.seconds.toFixed(1)} s</span>
          <span className="step-summary">{step.summary}</span>
          <span className="step-bar" aria-hidden="true">
            <span style={{ width: `${share * 100}%` }} />
          </span>
        </summary>
        <div className="step-body">
          {step.sections.map((section, i) => (
            <SectionView key={i} section={section} />
          ))}
        </div>
      </details>
    </li>
  );
}

type Props = {
  question?: string;
  steps?: Step[];
  waiting: boolean;
  error?: string;
  onClose: () => void;
};

export function Activity({ question, steps, waiting, error, onClose }: Props) {
  const total = steps?.reduce((sum, s) => sum + s.seconds, 0) ?? 0;
  return (
    <aside className="activity" aria-label="Activity">
      <div className="activity-head">
        <h2>Activity</h2>
        <button type="button" className="close" onClick={onClose} aria-label="Close activity">
          <svg viewBox="0 0 20 20" aria-hidden="true">
            <path d="M5 5l10 10M15 5 5 15" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" />
          </svg>
        </button>
      </div>
      <div className="activity-body">
        {!question && <p className="empty">Ask a question to see each step of the search and the answer.</p>}
        {question && <p className="activity-question">{question}</p>}
        {question && waiting && <p className="empty">Running. The steps appear when the answer is ready.</p>}
        {question && error && <p className="empty">No steps: {error}</p>}
        {steps && steps.length > 0 && (
          <>
            <p className="activity-total">
              {steps.length} steps, {total.toFixed(1)} s
            </p>
            <ol className="steps">
              {steps.map((step, i) => (
                <StepView key={i} step={step} total={total} />
              ))}
            </ol>
          </>
        )}
        {question && !waiting && !error && (!steps || steps.length === 0) && (
          <p className="empty">This answer has no trace. Restart the API to get one.</p>
        )}
      </div>
    </aside>
  );
}
