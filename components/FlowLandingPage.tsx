"use client";

import { useEffect, useRef } from "react";
import gsap from "gsap";
import { MotionPathPlugin } from "gsap/MotionPathPlugin";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import Lenis from "lenis";
import { CTA } from "@/components/CTA";
import { PipeTransition } from "@/components/PipeTransition";
import { ProcessDiagram } from "@/components/ProcessDiagram";
import { ScenePanel } from "@/components/ScenePanel";
import { ScrollProgress } from "@/components/ScrollProgress";
import { scenes, type MovementKind } from "@/data/scenes";

gsap.registerPlugin(ScrollTrigger, MotionPathPlugin);

const cameraMoves: Record<MovementKind, gsap.TweenVars> = {
  dolly: { scale: 1.12, xPercent: 0, yPercent: -1 },
  track: { scale: 1.07, xPercent: -6 },
  "lab-push": { scale: 1.12, xPercent: 2 },
  "equipment-track": { scale: 1.08, xPercent: -5 },
  crane: { scale: 1.12, yPercent: -8 },
  "macro-pull": { scale: 1, xPercent: -2 },
  "vehicle-track": { scale: 1.08, xPercent: -6 },
  "team-push": { scale: 1.1, yPercent: -1 },
};

export function FlowLandingPage() {
  const root = useRef<HTMLElement>(null);

  useEffect(() => {
    const page = root.current;
    if (!page) return;

    const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduceMotion) return;

    const lenis = new Lenis({
      lerp: 0.085,
      smoothWheel: true,
      wheelMultiplier: 0.9,
    });

    const raf = (time: number) => lenis.raf(time * 1000);
    const scrollToScene = (hash: string, immediate = false) => {
      const target = page.querySelector<HTMLElement>(hash);
      if (target) {
        lenis.scrollTo(target, { duration: immediate ? 0 : 1.05, immediate });
      }
    };
    const handleAnchorClick = (event: MouseEvent) => {
      const anchor = (event.target as HTMLElement).closest<HTMLAnchorElement>('a[href^="#"]');
      const hash = anchor?.getAttribute("href");
      if (!hash || hash === "#") return;

      event.preventDefault();
      window.history.replaceState(null, "", hash);
      scrollToScene(hash);
    };

    lenis.on("scroll", ScrollTrigger.update);
    gsap.ticker.add(raf);
    gsap.ticker.lagSmoothing(0);
    page.addEventListener("click", handleAnchorClick);

    const context = gsap.context(() => {
      ScrollTrigger.create({
        trigger: page,
        start: "top top",
        end: "bottom bottom",
        onUpdate: (self) =>
          root.current?.style.setProperty("--flow-progress", `${self.progress * 100}%`),
      });

      const media = gsap.matchMedia();
      media.add("(min-width: 769px)", () => {
        gsap.utils.toArray<HTMLElement>(".flow-scene").forEach((section) => {
          const imageLayers = section.querySelectorAll<HTMLElement>(
            ".panel-image, .panel-placeholder",
          );
          const text = section.querySelector<HTMLElement>(".scene-copy");
          const line = section.querySelector<SVGPathElement>(".pipe-line");
          const pulse = section.querySelector<SVGCircleElement>(".flow-pulse");
          const path = section.querySelector<SVGPathElement>(".pipe-line");
          const movement = section.dataset.movement as MovementKind;
          const timeline = gsap.timeline({
            scrollTrigger: {
              trigger: section,
              start: "top top",
              end: "+=140%",
              scrub: 0.8,
              pin: true,
              anticipatePin: 1,
            },
          });

          if (section.id !== "refinery") {
            timeline.fromTo(
              text,
              { y: 18 },
              { y: 0, duration: 0.2 },
            );
          }

          timeline.to(imageLayers, { ...cameraMoves[movement], ease: "none", duration: 0.72 }, 0);

          if (line && path && pulse) {
            const length = line.getTotalLength();
            gsap.set(line, { strokeDasharray: length, strokeDashoffset: length });
            gsap.set(pulse, { autoAlpha: 0 });
            timeline
              .to(line, { strokeDashoffset: 0, duration: 0.3, ease: "none" }, 0.62)
              .to(pulse, { autoAlpha: 1, duration: 0.03 }, 0.64)
              .to(
                pulse,
                {
                  motionPath: { path, align: path, alignOrigin: [0.5, 0.5] },
                  ease: "none",
                  duration: 0.29,
                },
                0.64,
              );
          }

          if (section.dataset.transition === "branch") {
            timeline.fromTo(
              ".panel-laboratory",
              { clipPath: "inset(12% 18% 12% 18% round 2.5rem)" },
              { clipPath: "inset(0% 0% 0% 0% round 1.5rem)", duration: 0.18 },
              0.78,
            );
          }

          if (section.dataset.transition === "memory") {
            timeline.to(".memory-diagram", { autoAlpha: 0.5, duration: 0.22 }, 0.68);
          }
        });
      });

      media.add("(max-width: 768px)", () => {
        gsap.utils.toArray<HTMLElement>(".flow-scene").forEach((section) => {
          gsap.from(section.querySelector(".scene-content"), {
            y: 36,
            autoAlpha: 0,
            duration: 0.75,
            ease: "power2.out",
            scrollTrigger: { trigger: section, start: "top 78%" },
          });
        });
      });
    }, root);

    ScrollTrigger.refresh();
    if (window.location.hash) {
      requestAnimationFrame(() => scrollToScene(window.location.hash, true));
    }

    return () => {
      context.revert();
      lenis.destroy();
      gsap.ticker.remove(raf);
      page.removeEventListener("click", handleAnchorClick);
    };
  }, []);

  return (
    <main ref={root} className="flow-page">
      <header className="site-header">
        <a className="brand" href="#">
          <span className="brand-mark" />
          FLOW SYSTEMS
        </a>
        <nav aria-label="Primary">
          <a href="#network">Process</a>
          <a href="#team">Expertise</a>
          <a href="#contact">Contact</a>
        </nav>
      </header>
      <ScrollProgress scenes={scenes} />
      <div className="memory-diagram">
        <ProcessDiagram subtle />
      </div>
      {scenes.map((scene) => (
        <section
          className={`flow-scene scene-${scene.id}`}
          id={scene.id}
          data-movement={scene.movement}
          data-transition={scene.transition}
          key={scene.id}
        >
          <div className="scene-content">
            <ScenePanel scene={scene}>
              <div className="scene-copy">
                <p className="eyebrow">
                  {scene.index} / {scene.eyebrow}
                </p>
                <h1 className={scene.id === "refinery" ? "hero-title" : undefined}>
                  {scene.title}
                </h1>
                {scene.description && <p className="scene-description">{scene.description}</p>}
                {scene.labels && (
                  <div className="expertise-labels">
                    {scene.labels.map((label) => (
                      <span key={label}>{label}</span>
                    ))}
                  </div>
                )}
              </div>
            </ScenePanel>
          </div>
          <PipeTransition kind={scene.transition} label={scene.transitionTitle} />
        </section>
      ))}
      <CTA />
    </main>
  );
}
