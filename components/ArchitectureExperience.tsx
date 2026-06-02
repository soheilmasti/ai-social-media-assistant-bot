"use client";

import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import { useCallback, useEffect, useLayoutEffect, useRef, useState } from "react";
import { createInitialCameraState, type CameraState } from "@/components/CameraRig";
import { LoadingScreen } from "@/components/LoadingScreen";
import { SceneCanvas } from "@/components/SceneCanvas";
import { ScrollText } from "@/components/ScrollText";
import { cameraScenes } from "@/lib/cameraScenes";
import { useLenis } from "@/lib/useLenis";

gsap.registerPlugin(ScrollTrigger);

export function ArchitectureExperience() {
  const stageRef = useRef<HTMLElement | null>(null);
  const pinRef = useRef<HTMLDivElement | null>(null);
  const cameraStateRef = useRef<CameraState>(createInitialCameraState());
  const [activeScene, setActiveScene] = useState(0);
  const [isLoading, setIsLoading] = useState(true);
  const [isCompactViewport, setIsCompactViewport] = useState(false);
  const [isMobileSafari, setIsMobileSafari] = useState(false);
  const mobileOptimized = isCompactViewport || isMobileSafari;

  useLenis(!mobileOptimized);

  useEffect(() => {
    const updateDeviceProfile = () => {
      const ua = window.navigator.userAgent;
      const isSafari = /^((?!chrome|android).)*safari/i.test(ua);
      const isAppleMobile = /iPad|iPhone|iPod/.test(ua);

      setIsCompactViewport(window.matchMedia("(max-width: 820px)").matches);
      setIsMobileSafari(isSafari && isAppleMobile);
    };

    updateDeviceProfile();
    window.addEventListener("resize", updateDeviceProfile);
    window.addEventListener("orientationchange", updateDeviceProfile);

    return () => {
      window.removeEventListener("resize", updateDeviceProfile);
      window.removeEventListener("orientationchange", updateDeviceProfile);
    };
  }, []);

  const handleReady = useCallback(() => {
    setIsLoading(false);
  }, []);

  useLayoutEffect(() => {
    const stage = stageRef.current;
    const pin = pinRef.current;

    if (!stage || !pin) {
      return;
    }

    const context = gsap.context(() => {
      const timeline = gsap.timeline({
        defaults: { ease: "none" },
        scrollTrigger: {
          trigger: stage,
          start: "top top",
          end: () => `+=${window.innerHeight * (cameraScenes.length + 1.25)}`,
          scrub: mobileOptimized ? 0.75 : 1.15,
          pin: mobileOptimized ? false : pin,
          anticipatePin: 1,
          invalidateOnRefresh: true,
          onUpdate: (self) => {
            const sceneIndex = Math.min(
              cameraScenes.length - 1,
              Math.floor(self.progress * (cameraScenes.length - 1) + 0.0001)
            );
            setActiveScene(sceneIndex);
          }
        }
      });

      cameraScenes.slice(1).forEach((scene) => {
        timeline.to(
          cameraStateRef.current.position,
          {
            x: scene.camera[0],
            y: scene.camera[1],
            z: scene.camera[2],
            duration: 1
          },
          ">"
        );
        timeline.to(
          cameraStateRef.current.target,
          {
            x: scene.target[0],
            y: scene.target[1],
            z: scene.target[2],
            duration: 1
          },
          "<"
        );
        timeline.to(
          cameraStateRef.current,
          {
            focalLength: scene.focalLength,
            duration: 1
          },
          "<"
        );
      });

      ScrollTrigger.refresh();
    }, stage);

    return () => {
      context.revert();
    };
  }, [mobileOptimized]);

  return (
    <main
      className={`architecture-page ${mobileOptimized ? "mobile-optimized" : ""} ${
        isMobileSafari ? "mobile-safari" : ""
      }`}
    >
      <LoadingScreen visible={isLoading} />

      <header className="site-chrome">
        <div className="brand-lockup" aria-label="Neon Noodle Unit">
          <span>Neon Noodle Unit</span>
          <span>Street Food Kiosk</span>
        </div>
        <div className="section-count" aria-label="Current section">
          {cameraScenes[activeScene].index} / {cameraScenes.length.toString().padStart(2, "0")}
        </div>
      </header>

      <nav className="progress-rail" aria-label="Kiosk showcase scenes">
        {cameraScenes.map((scene, index) => (
          <span
            key={scene.id}
            className={`progress-dot ${activeScene === index ? "active" : ""}`}
            aria-label={scene.title}
          />
        ))}
      </nav>

      <section ref={stageRef} className="experience-stage">
        <div ref={pinRef} className="canvas-pin">
          <div className="canvas-wrap">
            <SceneCanvas
              cameraStateRef={cameraStateRef}
              mobileOptimized={mobileOptimized}
              onReady={handleReady}
            />
          </div>

          <div className="mobile-fallback" aria-hidden="true">
            <div className="mobile-massing" />
          </div>

          <div className="canvas-vignette" />
          <ScrollText activeScene={activeScene} />
        </div>
      </section>
    </main>
  );
}
