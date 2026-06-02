const steps = ["Refinery", "Lab", "Preparation", "Silos", "Pumps", "Filling", "Team"];

export function ProcessDiagram({ subtle = false }: { subtle?: boolean }) {
  return (
    <div className={`process-diagram ${subtle ? "diagram-subtle" : ""}`} aria-hidden="true">
      <svg viewBox="0 0 1100 176" preserveAspectRatio="none">
        <path
          className="diagram-path"
          d="M58 88 H207 C231 88 231 44 255 44 H365 C389 44 389 130 413 130 H524 C548 130 548 56 572 56 H683 C707 56 707 112 731 112 H842 C866 112 866 68 890 68 H1042"
        />
        {steps.map((step, index) => (
          <g key={step} transform={`translate(${58 + index * 164}, ${index % 2 ? 44 : 88})`}>
            <circle r="5" />
            <text y="28">{step}</text>
          </g>
        ))}
      </svg>
    </div>
  );
}
