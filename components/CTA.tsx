import { ProcessDiagram } from "@/components/ProcessDiagram";

export function CTA() {
  return (
    <section className="cta-section" id="contact">
      <ProcessDiagram subtle />
      <div className="cta-content">
        <p className="eyebrow">Next System / 09</p>
        <h2>Let&apos;s build a more precise industrial flow.</h2>
        <div className="cta-actions">
          <a className="button-primary" href="mailto:engineering@example.com">
            Contact Our Team
          </a>
          <a className="button-secondary" href="#">
            Download Company Profile
          </a>
          <a className="button-tertiary" href="#network">
            Explore Our Process
          </a>
        </div>
      </div>
    </section>
  );
}
