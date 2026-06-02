import type { Scene } from "@/data/scenes";

export function ScrollProgress({ scenes }: { scenes: Scene[] }) {
  return (
    <aside className="scroll-progress" aria-label="Process scenes">
      <div className="progress-track">
        <span className="progress-line" />
      </div>
      <ol>
        {scenes.map((scene) => (
          <li key={scene.id}>
            <a href={`#${scene.id}`}>
              <span>{scene.index}</span>
              <strong>{scene.eyebrow}</strong>
            </a>
          </li>
        ))}
      </ol>
    </aside>
  );
}
