export type TransitionKind =
  | "pipe"
  | "branch"
  | "blueprint"
  | "contour"
  | "pulse"
  | "aperture"
  | "people"
  | "memory";

export type MovementKind =
  | "dolly"
  | "track"
  | "lab-push"
  | "equipment-track"
  | "crane"
  | "macro-pull"
  | "vehicle-track"
  | "team-push";

export interface Scene {
  id: string;
  index: string;
  eyebrow: string;
  title: string;
  description?: string;
  image: string;
  placeholder: string;
  movement: MovementKind;
  transition: TransitionKind;
  transitionTitle: string;
  labels?: string[];
}

export const scenes: Scene[] = [
  {
    id: "refinery",
    index: "01",
    eyebrow: "Refinery Overview",
    title: "Engineering the Flow",
    description: "Refining, testing, storing, and delivering with precision.",
    image: "/images/refinery-overview.jpg",
    placeholder: "Refinery Overview",
    movement: "dolly",
    transition: "pipe",
    transitionTitle: "Pipe Extraction",
  },
  {
    id: "network",
    index: "02",
    eyebrow: "Process Network",
    title: "Controlled flow begins with intelligent infrastructure.",
    image: "/images/process-network.jpg",
    placeholder: "Process Network",
    movement: "track",
    transition: "branch",
    transitionTitle: "Branching Pipe Frame Reveal",
  },
  {
    id: "laboratory",
    index: "03",
    eyebrow: "Laboratory",
    title: "Quality is tested before the process moves forward.",
    image: "/images/laboratory.jpg",
    placeholder: "Laboratory",
    movement: "lab-push",
    transition: "blueprint",
    transitionTitle: "Blueprint to Reality",
  },
  {
    id: "preparation",
    index: "04",
    eyebrow: "Preparation Hall",
    title: "Preparation transforms raw material into controlled output.",
    image: "/images/preparation-hall.jpg",
    placeholder: "Preparation Hall",
    movement: "equipment-track",
    transition: "contour",
    transitionTitle: "Flow Line Contour Morph",
  },
  {
    id: "storage",
    index: "05",
    eyebrow: "Silos / Storage",
    title: "Storage designed for scale, safety, and continuity.",
    image: "/images/silos.jpg",
    placeholder: "Silos / Storage",
    movement: "crane",
    transition: "pulse",
    transitionTitle: "Flow Pulse Transfer",
  },
  {
    id: "pumps",
    index: "06",
    eyebrow: "Pump Systems",
    title: "Pressure, transfer, and control engineered in detail.",
    image: "/images/pump-systems.jpg",
    placeholder: "Pump Systems",
    movement: "macro-pull",
    transition: "aperture",
    transitionTitle: "Valve Aperture Reveal",
  },
  {
    id: "loading",
    index: "07",
    eyebrow: "Vehicle Filling / Loading Bay",
    title: "From system to delivery, precision reaches the final point.",
    image: "/images/loading-bay.jpg",
    placeholder: "Vehicle Filling / Loading Bay",
    movement: "vehicle-track",
    transition: "people",
    transitionTitle: "Pipeline to People",
  },
  {
    id: "team",
    index: "08",
    eyebrow: "Expert Team",
    title: "Behind every system, a team that understands the whole process.",
    image: "/images/expert-team.jpg",
    placeholder: "Expert Team",
    movement: "team-push",
    transition: "memory",
    transitionTitle: "System Memory Fade",
    labels: [
      "Process Engineering",
      "Quality Control",
      "Storage Systems",
      "Transfer Operations",
      "Technical Support",
    ],
  },
];
