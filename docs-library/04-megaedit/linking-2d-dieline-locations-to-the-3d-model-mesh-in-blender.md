---
title: "Linking 2D Dieline Locations to the 3D Model Mesh in Blender | ME_3D_006"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1298/mapping-your-3d-mesh-to-your-2d-template-in-blender-for-megaedit-3d-me_3d_006"
type: "tutorial"
date: "2024-06-12"
tags: [megaedit-3d, blender-2-79, uv-mapping, element-islands, three-plugin, json-export]
relevance: "medium"
---

## Summary
Positioning UV "element islands" over the correct dieline areas in Blender, then exporting the model as JSON with the THREE plugin.

## Key takeaways
- In Edit mode, select the mesh faces for a target area (e.g. one box face); in the `UV/Image Editor` select its island (enable the island selection option at the bottom; right-click to select).
- Move/scale/rotate the island onto the matching dieline area: `G` grab, `S` scale, `R` rotate. A mis-rotated logo in the preview is fixed by rotating the island here.
- Unmapped elements: select all (`A`) in both views, Shift+right-click to deselect positioned islands, then `G`/`S` them onto a plain area (e.g. the stock-colour area) so they always show the base colour. Mapping every island is optional.
- Export with the `THREE` plugin: `Export THREE` to a chosen file. The plugin is deprecated and must be requested from Infigo.
- After any Blender change the JSON must be re-exported and re-uploaded to Infigo.

## Related
[[adding-your-dieline-to-3d-blender-model]], [[linking-your-3d-model-to-your-megaedit-product]], [[what-you-will-need-to-configure-megaedit-3d]]
