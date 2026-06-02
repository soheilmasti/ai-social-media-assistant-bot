"use client";

import {
  ContactShadows,
  Environment,
  OrbitControls,
  Preload,
  useGLTF
} from "@react-three/drei";
import { Canvas } from "@react-three/fiber";
import { Suspense, useEffect, useMemo, useState, type MutableRefObject } from "react";
import { Box3, Mesh, Vector3 } from "three";
import { AnimatedEnvironment } from "@/components/AnimatedEnvironment";
import { CameraRig, type CameraState } from "@/components/CameraRig";

type SceneCanvasProps = {
  cameraStateRef: MutableRefObject<CameraState>;
  mobileOptimized?: boolean;
  onReady: () => void;
};

function BuildingModel() {
  const gltf = useGLTF("/models/building.glb", false, true);
  const transform = useMemo(() => {
    const box = new Box3().setFromObject(gltf.scene);
    const size = new Vector3();
    const center = new Vector3();

    box.getSize(size);
    box.getCenter(center);

    const maxAxis = Math.max(size.x, size.y, size.z) || 1;
    const scale = 5.6 / maxAxis;

    return {
      position: [-center.x * scale, -box.min.y * scale, -center.z * scale] as const,
      scale
    };
  }, [gltf.scene]);

  useEffect(() => {
    gltf.scene.traverse((child) => {
      const mesh = child as Mesh;

      if (mesh.isMesh) {
        mesh.castShadow = true;
        mesh.receiveShadow = true;
      }
    });
  }, [gltf.scene]);

  return (
    <primitive
      object={gltf.scene}
      position={transform.position}
      rotation={[0, -0.18, 0]}
      scale={transform.scale}
    />
  );
}

function PlaceholderBuilding() {
  return (
    <group rotation={[0, -0.18, 0]}>
      <mesh castShadow receiveShadow position={[0, 0.42, 0]}>
        <boxGeometry args={[2.7, 0.84, 2.05]} />
        <meshStandardMaterial color="#c9bcaa" roughness={0.68} metalness={0.05} />
      </mesh>
      <mesh castShadow receiveShadow position={[-0.5, 1.25, -0.05]}>
        <boxGeometry args={[2.05, 0.92, 1.7]} />
        <meshStandardMaterial color="#d7cbbd" roughness={0.62} metalness={0.04} />
      </mesh>
      <mesh castShadow receiveShadow position={[0.72, 1.68, -0.12]}>
        <boxGeometry args={[1.42, 0.76, 1.45]} />
        <meshStandardMaterial color="#bba88f" roughness={0.72} metalness={0.04} />
      </mesh>
      <mesh castShadow receiveShadow position={[0, 2.12, 0.18]}>
        <boxGeometry args={[3.15, 0.12, 2.3]} />
        <meshStandardMaterial color="#f0e8dd" roughness={0.5} metalness={0.08} />
      </mesh>
      {[-0.92, -0.28, 0.36, 1.0].map((x) => (
        <mesh key={x} position={[x, 1.25, 0.82]} receiveShadow>
          <boxGeometry args={[0.34, 0.54, 0.035]} />
          <meshStandardMaterial
            color="#59686a"
            emissive="#1d2a2a"
            metalness={0.28}
            roughness={0.18}
          />
        </mesh>
      ))}
      <mesh castShadow receiveShadow position={[0, 0.08, 1.38]}>
        <boxGeometry args={[3.2, 0.16, 0.9]} />
        <meshStandardMaterial color="#aa9177" roughness={0.8} />
      </mesh>
    </group>
  );
}

function SceneContent({
  hasModel,
  cameraStateRef,
  mobileOptimized = false
}: {
  hasModel: boolean;
  cameraStateRef: MutableRefObject<CameraState>;
  mobileOptimized?: boolean;
}) {
  return (
    <>
      <color attach="background" args={["#030407"]} />
      <fog attach="fog" args={["#030407", 9, 22]} />
      <ambientLight intensity={mobileOptimized ? 0.34 : 0.44} color="#b8c4dc" />
      <directionalLight
        castShadow={!mobileOptimized}
        color="#b7d7ff"
        intensity={mobileOptimized ? 1.05 : 1.48}
        position={[5, 7, 4]}
        shadow-camera-far={22}
        shadow-camera-left={-8}
        shadow-camera-right={8}
        shadow-camera-top={8}
        shadow-camera-bottom={-8}
        shadow-mapSize-width={2048}
        shadow-mapSize-height={2048}
      />
      <hemisphereLight args={["#303d58", "#020304", mobileOptimized ? 0.62 : 0.84]} />

      <Suspense fallback={null}>
        {hasModel ? <BuildingModel /> : <PlaceholderBuilding />}
        <AnimatedEnvironment mobileOptimized={mobileOptimized} />
        <Environment preset="night" environmentIntensity={mobileOptimized ? 0.22 : 0.34} />
        {!mobileOptimized ? (
          <ContactShadows
            frames={1}
            opacity={0.44}
            scale={12}
            blur={2.4}
            far={5.2}
            position={[0, 0.03, 0]}
          />
        ) : null}
        <Preload all />
      </Suspense>

      <CameraRig cameraStateRef={cameraStateRef} />
      {process.env.NODE_ENV === "development" ? (
        <OrbitControls
          enabled={false}
          enablePan={false}
          enableZoom={false}
          makeDefault={false}
        />
      ) : null}
    </>
  );
}

export function SceneCanvas({
  cameraStateRef,
  mobileOptimized = false,
  onReady
}: SceneCanvasProps) {
  const [hasModel, setHasModel] = useState(false);
  const [checkedModel, setCheckedModel] = useState(false);

  useEffect(() => {
    let cancelled = false;

    fetch("/models/building.glb", { method: "HEAD" })
      .then((response) => {
        if (!cancelled) {
          setHasModel(response.ok);
        }
      })
      .catch(() => {
        if (!cancelled) {
          setHasModel(false);
        }
      })
      .finally(() => {
        if (!cancelled) {
          setCheckedModel(true);
          window.setTimeout(onReady, 650);
        }
      });

    return () => {
      cancelled = true;
    };
  }, [onReady]);

  return (
    <Canvas
      shadows={!mobileOptimized}
      dpr={mobileOptimized ? [1, 1.15] : [1, 1.75]}
      gl={{
        antialias: !mobileOptimized,
        alpha: false,
        powerPreference: mobileOptimized ? "low-power" : "high-performance"
      }}
      camera={{
        position: [8.2, 4.6, 9.4],
        fov: 38,
        near: 0.1,
        far: 100
      }}
    >
      {checkedModel ? (
        <SceneContent
          hasModel={hasModel}
          cameraStateRef={cameraStateRef}
          mobileOptimized={mobileOptimized}
        />
      ) : null}
    </Canvas>
  );
}
