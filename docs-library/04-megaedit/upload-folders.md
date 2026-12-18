---
title: "Upload folders"
source: "infigo-academy"
url: "https://academy.infigo.net/p/1748/upload-folders"
type: "article"
date: "2021-09-12"
tags: [upload-folders, cloud-storage, resources, custom-data-category-id, post-processor, infigo-sync]
relevance: "low"
---

## Summary
Platform feature giving cloud storage folders for resources used by various operations, optionally linked to plugins and Custom Data.

## Key takeaways
- Path: `Configuration > Resources > Upload Folders`.
- New record fields: name (unique), description (optional), `Folder` (server folder name, unique), `Active`, `Valid` (evaluated from the folder), `Post Processor System Name` (lists plugins that work with upload folders), `Custom Data Category Id` (links files and related data for plugins).
- `Manage` per row: `Upload`, `Delete` (select first), `Rename` (name unique within folder; rename does NOT trigger a Custom Data update).
- Folder contents can also be managed via Infigo Sync (Catfish Sync).

## Related
[[custom-data-category]]
