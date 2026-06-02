"use client";

import Image from "next/image";
import { useState } from "react";
import type { Scene } from "@/data/scenes";

interface ScenePanelProps {
  scene: Scene;
  children: React.ReactNode;
}

export function ScenePanel({ scene, children }: ScenePanelProps) {
  const [failed, setFailed] = useState(false);

  return (
    <div
      className={`scene-panel panel-${scene.id}`}
      data-movement={scene.movement}
      data-has-image={!failed}
    >
      <div className="panel-glow" />
      <div className={`panel-placeholder placeholder-${scene.id}`}>
        <span>{scene.placeholder}</span>
      </div>
      {!failed && (
        <Image
          className="panel-image"
          src={scene.image}
          alt={`${scene.eyebrow} industrial process view`}
          fill
          sizes="(max-width: 768px) 94vw, 72vw"
          priority={scene.id === "refinery"}
          loading={scene.id === "network" ? "eager" : undefined}
          onError={() => setFailed(true)}
        />
      )}
      <div className="panel-vignette" />
      {children}
      <div className="panel-calibration" aria-hidden="true">
        <span>{scene.index}</span>
        <span>FLOW / {scene.id.toUpperCase()}</span>
      </div>
    </div>
  );
}
