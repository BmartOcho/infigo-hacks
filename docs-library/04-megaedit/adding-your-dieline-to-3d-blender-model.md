---
title: "Adding your Dieline to 3D Blender Model | ME_3D_005"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1297/adding-your-2d-dieline-or-template-to-blender-for-megaedit-3d-me_3d_005"
type: "tutorial"
date: "2024-06-12"
tags: [megaedit-3d, blender-2-79, uv-mapping, material, cycles-render, dieline]
relevance: "medium"
---

## Summary
Blender 2.79 steps to import the dieline image and assign it as a material texture on the 3D model. Not a Blender tutorial; only the process needed for MegaEdit 3D.

## Key takeaways
- Open the dieline in the `UV/Image Editor`: `Image > Open Image`.
- Add a new material in the `Materials` tab (model colour changes).
- In the `Node Editor`, switch render mode to `Cycles Render`, add an `Image Texture` node, connect its Colour output to the material Colour input, and assign the dieline image to it.
- If the image is not wrapped onto the model, there is no UV mapping yet: in the 3D viewer press `Tab` (Edit mode), `A` (select all), then `U` > `Smart UV Project`. This splits the mesh into "islands" placed on the 2D image (initially a mess); refine in the next step.
- Smart UV Project options can be edited if prompted.

## Related
[[linking-2d-dieline-locations-to-the-3d-model-mesh-in-blender]], [[creating-your-2d-dieline-or-template-for-megaedit-3d]]
