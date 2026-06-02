import type { TransitionKind } from "@/data/scenes";

const paths: Record<TransitionKind, string> = {
  pipe: "M24 56 H342 C405 56 401 170 474 170 H720 C782 170 786 112 844 112 H1170",
  branch:
    "M24 112 H242 C294 112 302 26 360 26 H962 Q1034 26 1034 94 V176 Q1034 214 996 214 H372 Q328 214 328 170 V78",
  blueprint:
    "M24 188 H240 V44 H456 V188 H668 V62 H892 V188 H1170",
  contour:
    "M24 178 H290 V98 Q290 42 346 42 H438 Q494 42 494 98 V178 H602 V70 Q602 26 646 26 H760 Q804 26 804 70 V178 H1170",
  pulse:
    "M24 54 H244 V126 H520 C570 126 574 190 630 190 H878 C932 190 938 100 984 100 H1170",
  aperture:
    "M24 120 H408 C462 120 476 46 548 46 H650 C722 46 736 120 792 120 H1170",
  people:
    "M24 160 H302 L392 78 L482 160 L572 62 L662 160 L752 82 L842 160 H1170",
  memory:
    "M24 142 H176 V76 H330 V142 H482 V76 H636 V142 H790 V76 H944 V142 H1170",
};

interface PipeTransitionProps {
  kind: TransitionKind;
  label: string;
}

export function PipeTransition({ kind, label }: PipeTransitionProps) {
  const path = paths[kind];

  return (
    <div className={`pipe-transition pipe-${kind}`} aria-hidden="true">
      <p className="transition-label">{label}</p>
      <svg viewBox="0 0 1200 240" preserveAspectRatio="none">
        {kind === "blueprint" && (
          <g className="blueprint-grid">
            {Array.from({ length: 7 }, (_, index) => (
              <path key={index} d={`M0 ${34 + index * 26} H1200`} />
            ))}
          </g>
        )}
        {kind === "aperture" && (
          <g className="valve-ring">
            <circle cx="600" cy="120" r="74" />
            <circle cx="600" cy="120" r="49" />
          </g>
        )}
        <path className="pipe-rail" d={path} />
        <path className="pipe-line" d={path} />
        <circle className="flow-pulse" r="6" />
      </svg>
    </div>
  );
}
