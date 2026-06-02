# 3D Model

Place the production architectural model at:

```text
public/models/building.glb
```

The app checks for `/models/building.glb` at runtime. If the file is not present, the scene automatically renders a simple architectural massing model made from real 3D geometry, so the scroll-driven camera sequence still works during development.

Recommended export settings:

- Format: binary GLB
- Units: meters
- Origin: centered near the main building footprint
- Approximate bounds: 4 to 8 meters wide for the default camera path
- Materials: PBR metallic/roughness
- Geometry: joined or instanced meshes where possible
- Textures: compressed where possible before export
