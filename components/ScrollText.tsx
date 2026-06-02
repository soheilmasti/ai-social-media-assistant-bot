"use client";

import { motion } from "framer-motion";
import { cameraScenes } from "@/lib/cameraScenes";

type ScrollTextProps = {
  activeScene: number;
};

export function ScrollText({ activeScene }: ScrollTextProps) {
  return (
    <div className="text-layer" aria-live="polite">
      {cameraScenes.map((scene, index) => {
        const isActive = index === activeScene;
        const Heading = index === 0 ? "h1" : "h2";

        return (
          <motion.section
            key={scene.id}
            className={`scene-copy ${scene.textAlign}`}
            initial={false}
            animate={{
              opacity: isActive ? 1 : 0,
              y: isActive ? 0 : 26,
              filter: isActive ? "blur(0px)" : "blur(10px)"
            }}
            transition={{ duration: 0.75, ease: [0.22, 1, 0.36, 1] }}
          >
            <div className="scene-index">
              <span>{scene.index}</span>
              <span>{scene.id}</span>
            </div>
            <Heading>{scene.title}</Heading>
            <p>{scene.description}</p>
          </motion.section>
        );
      })}
    </div>
  );
}
