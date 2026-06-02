"use client";

import { MeshReflectorMaterial } from "@react-three/drei";
import { Vector2 } from "three";
import { useMemo } from "react";

type AnimatedEnvironmentProps = {
  mobileOptimized?: boolean;
};

function NightFloor({ mobileOptimized = false }: AnimatedEnvironmentProps) {
  const normalScale = useMemo(() => new Vector2(0.04, 0.04), []);

  return (
    <group>
      <mesh receiveShadow rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.045, 0]}>
        <planeGeometry args={[30, 30, 1, 1]} />
        <MeshReflectorMaterial
          blur={mobileOptimized ? [50, 18] : [180, 64]}
          color="#050609"
          metalness={0.08}
          mirror={mobileOptimized ? 0.08 : 0.18}
          mixBlur={0.82}
          normalScale={normalScale}
          roughness={0.68}
        />
      </mesh>

      <mesh receiveShadow rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.032, 0]}>
        <circleGeometry args={[5.9, 128]} />
        <meshStandardMaterial
          color="#090d14"
          emissive="#0d1420"
          emissiveIntensity={0.22}
          roughness={0.76}
          metalness={0.05}
        />
      </mesh>
    </group>
  );
}

function SoftBackdrop({ mobileOptimized = false }: AnimatedEnvironmentProps) {
  return (
    <group>
      <mesh position={[0, 4.8, -9.5]}>
        <planeGeometry args={[18, 9]} />
        <meshStandardMaterial
          color="#09101d"
          emissive="#111a2c"
          emissiveIntensity={mobileOptimized ? 0.16 : 0.24}
          transparent
          opacity={0.48}
          roughness={1}
          depthWrite={false}
        />
      </mesh>

      <mesh position={[-6.8, 2.7, -4.8]} rotation={[0, 0.55, 0]}>
        <planeGeometry args={[3.8, 4.8]} />
        <meshStandardMaterial
          color="#14243d"
          emissive="#183456"
          emissiveIntensity={mobileOptimized ? 0.12 : 0.2}
          transparent
          opacity={0.24}
          roughness={1}
          depthWrite={false}
        />
      </mesh>

      <mesh position={[6.8, 2.6, -4.8]} rotation={[0, -0.55, 0]}>
        <planeGeometry args={[3.8, 4.8]} />
        <meshStandardMaterial
          color="#1c1424"
          emissive="#351d42"
          emissiveIntensity={mobileOptimized ? 0.1 : 0.18}
          transparent
          opacity={0.2}
          roughness={1}
          depthWrite={false}
        />
      </mesh>
    </group>
  );
}

function FocusLights({ mobileOptimized = false }: AnimatedEnvironmentProps) {
  return (
    <group>
      <pointLight
        color="#f5f0df"
        intensity={mobileOptimized ? 2.8 : 4.6}
        distance={13}
        position={[2.8, 3.2, 5.4]}
      />
      <pointLight
        color="#ffd59a"
        intensity={mobileOptimized ? 4.2 : 7.2}
        distance={6.8}
        position={[0.25, 1.72, 2.35]}
      />
      <pointLight
        color="#fff2cf"
        intensity={mobileOptimized ? 2.6 : 4.8}
        distance={5.2}
        position={[-0.85, 1.35, 1.55]}
      />
      <pointLight
        color="#ffb870"
        intensity={mobileOptimized ? 1.8 : 3.4}
        distance={4.8}
        position={[1.05, 1.25, 1.15]}
      />
      <pointLight
        color="#8fb6ff"
        intensity={mobileOptimized ? 0.8 : 1.4}
        distance={15}
        position={[-5.4, 3.7, -3.8]}
      />
      <pointLight
        color="#ff8bd8"
        intensity={mobileOptimized ? 0.48 : 0.92}
        distance={12}
        position={[5.8, 3.1, -4.6]}
      />
      <spotLight
        castShadow={!mobileOptimized}
        color="#fff8e8"
        intensity={mobileOptimized ? 3.8 : 6.6}
        angle={0.42}
        penumbra={0.88}
        distance={13}
        position={[0, 3.7, 5.2]}
      />
      <mesh position={[0, 1.65, 2.46]} rotation={[0, 0, 0]}>
        <planeGeometry args={[2.2, 0.58]} />
        <meshStandardMaterial
          color="#ffd49a"
          emissive="#ffb15e"
          emissiveIntensity={mobileOptimized ? 0.7 : 1.15}
          transparent
          opacity={0.18}
          roughness={0.35}
          depthWrite={false}
        />
      </mesh>
    </group>
  );
}

export function AnimatedEnvironment({ mobileOptimized = false }: AnimatedEnvironmentProps) {
  return (
    <group>
      <NightFloor mobileOptimized={mobileOptimized} />
      <SoftBackdrop mobileOptimized={mobileOptimized} />
      <FocusLights mobileOptimized={mobileOptimized} />
    </group>
  );
}
