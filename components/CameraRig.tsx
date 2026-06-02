"use client";

import { useFrame, useThree } from "@react-three/fiber";
import { MutableRefObject, useEffect, useMemo } from "react";
import { Vector3 } from "three";
import { initialCameraScene } from "@/lib/cameraScenes";

export type CameraState = {
  position: {
    x: number;
    y: number;
    z: number;
  };
  target: {
    x: number;
    y: number;
    z: number;
  };
  focalLength: number;
};

export function createInitialCameraState(): CameraState {
  return {
    position: {
      x: initialCameraScene.camera[0],
      y: initialCameraScene.camera[1],
      z: initialCameraScene.camera[2]
    },
    target: {
      x: initialCameraScene.target[0],
      y: initialCameraScene.target[1],
      z: initialCameraScene.target[2]
    },
    focalLength: initialCameraScene.focalLength
  };
}

type CameraRigProps = {
  cameraStateRef: MutableRefObject<CameraState>;
};

export function CameraRig({ cameraStateRef }: CameraRigProps) {
  const { camera } = useThree();
  const target = useMemo(() => new Vector3(), []);

  useEffect(() => {
    camera.position.set(
      cameraStateRef.current.position.x,
      cameraStateRef.current.position.y,
      cameraStateRef.current.position.z
    );
    target.set(
      cameraStateRef.current.target.x,
      cameraStateRef.current.target.y,
      cameraStateRef.current.target.z
    );
    camera.lookAt(target);
  }, [camera, cameraStateRef, target]);

  useFrame((_, delta) => {
    const state = cameraStateRef.current;
    const ease = 1 - Math.pow(0.001, delta);

    camera.position.lerp(
      target.set(state.position.x, state.position.y, state.position.z),
      ease
    );

    target.set(state.target.x, state.target.y, state.target.z);
    camera.lookAt(target);

    if ("setFocalLength" in camera) {
      camera.setFocalLength(state.focalLength);
    }
  });

  return null;
}
