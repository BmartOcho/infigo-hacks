---
title: "An overview of 3D Preview Configuration | ME_3D_003"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1294/an-overview-of-3d-preview-configuration-me_3d_003"
type: "tutorial"
date: "unknown"
tags: [megaedit, megaedit-3d, 3d-preview, blender, workflow, css-override, preview-type]
relevance: "high"
---

## Summary
The five-step workflow for building a MegaEdit 3D product: gather resources, link 2D and 3D in Blender, map the mesh, configure the MegaEdit product, then design the editor experience. A roadmap for the following ME_3D tutorials.

## Key takeaways
- Step 1 Gather: a 3D model and 2D image(s) (dieline or other template). More than one 2D image/page is allowed, each mapped to different model areas.
- Step 2 Link 2D and 3D: add both to one Blender file, define a material on the model whose colour is the 2D image (initially a mishmash).
- Step 3 Map mesh to template areas: select mesh elements in the 3D view and transform them on the 2D image. Mapping the entire mesh gives most versatility; mapping only chosen areas keeps the product locked down.
- Step 4 Configure MegaEdit: export a JSON from Blender, change a few lines in it, upload it to the storefront CSS Override area, edit a few lines of the 3D preview config, paste into the product. Normal MegaEdit config still applies (canvas, stock, output type, clipart).
- Step 5 Editor experience: overlay the 2D image on the MegaEdit canvas and place fixed input boxes (image, text, colour) matching the Blender mesh mapping so content lands on the 3D model.
- The MegaEdit side is light; most effort is Blender work. The dieline used for output must still be correct for print - 3D is only the preview.

## Related
[[what-you-will-need-to-configure-megaedit-3d]], [[creating-your-2d-dieline-or-template-for-megaedit-3d]], [[adding-your-dieline-to-3d-blender-model]], [[linking-2d-dieline-locations-to-the-3d-model-mesh-in-blender]], [[linking-your-3d-model-to-your-megaedit-product]], [[configuring-your-megaedit-product-for-3d-preview]]
