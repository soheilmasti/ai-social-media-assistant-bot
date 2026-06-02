"use client";

import { AnimatePresence, motion } from "framer-motion";

type LoadingScreenProps = {
  visible: boolean;
};

export function LoadingScreen({ visible }: LoadingScreenProps) {
  return (
    <AnimatePresence>
      {visible ? (
        <motion.div
          className="loading-screen"
          initial={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          transition={{ duration: 0.7, ease: [0.22, 1, 0.36, 1] }}
        >
          <div className="loading-mark">
            <p>Loading Spatial Sequence</p>
            <div className="loading-line" aria-hidden="true">
              <motion.span
                animate={{ x: ["-100%", "100%"] }}
                transition={{
                  duration: 1.35,
                  ease: "easeInOut",
                  repeat: Infinity
                }}
              />
            </div>
          </div>
        </motion.div>
      ) : null}
    </AnimatePresence>
  );
}
