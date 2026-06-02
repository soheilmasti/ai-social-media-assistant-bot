import type { Vector3Tuple } from "three";

export type CameraScene = {
  id: string;
  index: string;
  title: string;
  description: string;
  camera: Vector3Tuple;
  target: Vector3Tuple;
  focalLength: number;
  textAlign: "left" | "right";
};

export const cameraScenes: CameraScene[] = [
  {
    id: "hero",
    index: "01",
    title: "Midnight Noodle Kiosk",
    description:
      "A compact street-food landmark presented in a quiet night setting, with the entire frame built to hold attention on the kiosk.",
    camera: [10.2, 2.25, 9.4],
    target: [0, 1.55, 0],
    focalLength: 28,
    textAlign: "left"
  },
  {
    id: "counter",
    index: "02",
    title: "Order Window Glow",
    description:
      "A closer look at the service face, where signage, counter detail, and warm interior light make the ordering point immediately readable.",
    camera: [6.6, 1.75, 5.55],
    target: [0.12, 1.42, 0.22],
    focalLength: 36,
    textAlign: "right"
  },
  {
    id: "signage",
    index: "03",
    title: "Street-Level Branding",
    description:
      "The side profile keeps the kiosk recognizable from a distance, with a strong silhouette and clear branded surfaces.",
    camera: [-9.6, 2.05, 2.8],
    target: [-0.05, 1.55, -0.08],
    focalLength: 31,
    textAlign: "left"
  },
  {
    id: "night-market",
    index: "04",
    title: "Night Market Presence",
    description:
      "A restrained night-market view frames the kiosk as the only bright object in the scene, clean enough for product-style storytelling.",
    camera: [-8.4, 2.1, -8.8],
    target: [0, 1.5, -0.22],
    focalLength: 30,
    textAlign: "right"
  },
  {
    id: "service",
    index: "05",
    title: "Designed For Rush Hour",
    description:
      "The tighter angle shows how the compact footprint can still feel operational, memorable, and ready for high-volume service.",
    camera: [8.2, 2.0, -7.7],
    target: [0.08, 1.52, -0.12],
    focalLength: 32,
    textAlign: "left"
  },
  {
    id: "overview",
    index: "06",
    title: "A Small Icon For The City",
    description:
      "The final overview presents the kiosk as a complete night-time object: simple, focused, and easy to remember.",
    camera: [2.2, 3.6, 11.4],
    target: [0, 1.55, 0],
    focalLength: 27,
    textAlign: "right"
  }
];

export const initialCameraScene = cameraScenes[0];
