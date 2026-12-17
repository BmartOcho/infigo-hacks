---
title: "Infigo REST API — EditorV2 endpoints"
source: "infigo-openapi"
url: "https://api.public.infigosoftware.rocks/"
type: "api-ref"
date: "2026-12-17"
tags: [api, openapi, rest, editor-v2]
relevance: "high"
---

# Infigo API — EditorV2

## Summary

1 operation(s) tagged `EditorV2` in the Infigo public OpenAPI 3.0 spec (build 20234, fetched 2026-12-17). Base URL: `https://<your-storefront-host>/services/api`. Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].

## Key takeaways

- `POST /v2/editor/duplicatejob` — Duplicate job

## Endpoints

### `POST /v2/editor/duplicatejob`

**Duplicate job** — operationId `EditorV2_DuplicateJob`

Creates an exact copy of an existing job including all variable data, artwork, and customizations. The duplicated job receives a new unique ID while preserving all design elements from the original. Useful for creating variations of existing orders or allowing customers to reorder with modifications. This V2 endpoint returns a structured response model with additional metadata compared to the V1 DuplicateJob endpoint.

**Request body**: [`InfigoDuplicateJobRequest`](infigo-api-schemas.md#infigoduplicatejobrequest) — content types: `application/json`

Duplication request containing the source job ID and optional configuration for the new job.

| Status | Returns | Meaning |
|---|---|---|
| 200 | [`InfigoJobDuplicatedResponse`](infigo-api-schemas.md#infigojobduplicatedresponse) | Job duplicated successfully. Response includes the new job ID. |
| 400 | [`InfigoProblemDetails`](infigo-api-schemas.md#infigoproblemdetails) | Validation failed, including when the source job ID is not found or cannot be duplicated. Errors lists the failing fields. |
| 415 | [`InfigoProblemDetails`](infigo-api-schemas.md#infigoproblemdetails) | The request body is not sent as JSON (Content-Type: application/json). |
| 500 | [`InfigoProblemDetails`](infigo-api-schemas.md#infigoproblemdetails) | The job could not be duplicated due to a server error. |
| 401 | `string` | Authorization details are invalid. |
| 403 | `string` | Authorization details are invalid. |

## Related

- [[infigo-api-auth-and-rate-limits]]
- [[infigo-api-schemas]] — schemas used here: `InfigoDuplicateJobRequest`, `InfigoJobDuplicatedResponse`, `InfigoProblemDetails`
