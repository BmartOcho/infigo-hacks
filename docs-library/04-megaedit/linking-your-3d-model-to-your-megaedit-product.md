---
title: "Linking your 3D Model to your MegaEdit Product | ME_3D_007"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1299/configuring-your-megaedit-product-for-3d-me_3d_007"
type: "tutorial"
date: "2024-06-13"
tags: [megaedit-3d, preview-type, preview-config, css-override, dbgname, mapdiffuse, scenelink, 3d-preview]
relevance: "high"
---

## Summary
Back-end configuration: edit the Blender-exported JSON, upload it to CSS Override, build the 3D preview config, and set the MegaEdit product's page count and `Preview Type`. The front-end editor experience is covered in [[configuring-your-megaedit-product-for-3d-preview]].

## Key takeaways
- In the exported JSON, find the `materials` section. Change `DbgName` to link the material (2D image) to a MegaEdit page: `"DbgName":"<Name>Page_1|width=2048&x=0&y=0&bgLayer=true"` means page 1 of the product drives that material; `..Page_2..` = page 2. Add a second line `mapDiffuse` as a fallback if artwork is unavailable.
- Upload the modified JSON in the storefront `CSS Override` area and use `Copy` to get its link. Replace the leading number in the link (e.g. `2463522`) with `0`, giving `/0/Handler/CSSOverride/GetImage/<n>/<file>.json`. Put it in BOTH `sceneLink` and `softwareRendererScene` of the config.
- Product (MegaEdit config options): set the number of pages equal to the number of 2D images used in Blender; set `Preview Type` = `3D Preview` (requires the purchased 3D module); paste the whole config into `Preview Config`.
- Resources: canvas the same size as the 2D image; a clipart category holding the 2D dielines/templates; mandatory Stock and Output Types; any other clipart/fonts. Tip: save the dieline with the material area transparent so stock colour controls on-screen material colour but is absent from output.
- Launch the editor and click `Preview` to see the 3D model mimic the canvas.
- The config also supports rotating/transforming the model, camera position, lights, auto-rotate animation (`animateScene`) and more.

## Code / config snippets
JSON edit:
```
"DbgName":"CatfishPage_1|width=2048&x=0&y=0&bgLayer=true", "mapDiffuse":"MyFile.png",
```
`Preview Config` (basic, from the guide; set `sceneLink`/`softwareRendererScene` to your JSON link):
```
{
  sceneLink: "", softwareRendererScene: "", useObjectLoader: false, showStats: false,
  computeVertexNormals: true, textureBackground: "#006633", forceSoftwareRenderer: false,
  showAddToBasketButton: true,
  camera: { cameraPos: { x: .5, z: -0.8, y: 0 }, fov: 80, zNear: null, zFar: null, up: { x: 0, y: 0, z: 1 } },
  background: null, //"#ff0000",
  controls: { type: "orbit" },
  lights: [
    { type: "ambient", color: "#FFFFFF", intensity: 1.6 },
    { type: "point", color: "#FFFFFF", pos: { x: -50, y: -200, z: -100 }, intensity: 0.18 },
    { type: "point", color: "#FFFFFF", pos: { x: 0, y: 40, z: 10 }, intensity: 0.18 },
    { type: "point", color: "#FFFFFF", pos: { x: 1, y: 8, z: 1 }, intensity: 0.18 }
  ],
  animateScene: { speedZ: 0.0023, speedX: 0, speedY: 0 },
  model: { translation: { x: 0, y: -1, z: 0 }, rotation: { x: 0, y: 0, z: 0 } }
}
```

## Related
[[linking-2d-dieline-locations-to-the-3d-model-mesh-in-blender]], [[configuring-your-megaedit-product-for-3d-preview]], [[an-overview-of-3d-preview-configuration]]
