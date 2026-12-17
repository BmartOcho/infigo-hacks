"""Convert the Infigo public OpenAPI spec (JSON) into grep-friendly markdown docs.

usage: python openapi_to_md.py <spec.json> <out_dir> <fetch_date>
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

SPEC_URL = "https://api-lambda.public.infigosoftware.rocks/openapi"
UI_URL = "https://api.public.infigosoftware.rocks/"
SCHEMAS_FILE = "infigo-api-schemas.md"
METHODS = ["get", "post", "put", "patch", "delete"]

spec = json.load(open(sys.argv[1], encoding="utf-8"))
out = Path(sys.argv[2])
fetched = sys.argv[3]
out.mkdir(parents=True, exist_ok=True)
schemas = spec.get("components", {}).get("schemas", {})
build = spec["info"]["version"]


def kebab(s):
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", s)
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def anchor(name):
    return name.lower()


def oneline(text):
    if not text:
        return ""
    return re.sub(r"\s+", " ", str(text)).strip().replace("|", "\\|")


def typ(s, link=True):
    if not s:
        return ""
    if "$ref" in s:
        n = s["$ref"].split("/")[-1]
        return f"[`{n}`]({SCHEMAS_FILE}#{anchor(n)})" if link else f"`{n}`"
    for key in ("allOf", "oneOf", "anyOf"):
        if key in s:
            return " / ".join(typ(x, link) for x in s[key])
    t = s.get("type", "object")
    if t == "array":
        return typ(s.get("items", {}), link) + "[]"
    if t == "object" and "additionalProperties" in s:
        ap = s["additionalProperties"]
        return "map<string, " + (typ(ap, link) if isinstance(ap, dict) else "any") + ">"
    out_t = f"`{t}`"
    if s.get("format"):
        out_t = f"`{t}({s['format']})`"
    if s.get("enum"):
        out_t += " enum: " + ", ".join(f"`{e}`" for e in s["enum"])
    return out_t


def refs_in(obj, acc):
    if isinstance(obj, dict):
        if "$ref" in obj:
            acc.add(obj["$ref"].split("/")[-1])
        for v in obj.values():
            refs_in(v, acc)
    elif isinstance(obj, list):
        for v in obj:
            refs_in(v, acc)
    return acc


# ---------- group operations by tag ----------
by_tag = defaultdict(list)
for path, item in spec["paths"].items():
    path_params = item.get("parameters", [])
    for m in METHODS:
        op = item.get(m)
        if not op:
            continue
        for tag in op.get("tags", ["Untagged"]):
            by_tag[tag].append((path, m, op, path_params))

tag_desc = {t["name"]: t.get("description", "") for t in spec.get("tags", [])}


def render_op(path, method, op, path_params):
    L = []
    dep = " *(deprecated)*" if op.get("deprecated") else ""
    L.append(f"### `{method.upper()} {path}`{dep}")
    L.append("")
    if op.get("summary"):
        L.append(f"**{oneline(op['summary'])}** — operationId `{op.get('operationId', '')}`")
        L.append("")
    if op.get("description") and op.get("description") != op.get("summary"):
        L.append(op["description"].strip())
        L.append("")
    params = path_params + op.get("parameters", [])
    if params:
        L.append("| Param | In | Required | Type | Description |")
        L.append("|---|---|---|---|---|")
        for p in params:
            if "$ref" in p:
                p = spec["components"]["parameters"][p["$ref"].split("/")[-1]]
            L.append(
                f"| `{p['name']}` | {p.get('in', '')} | {'yes' if p.get('required') else 'no'} "
                f"| {typ(p.get('schema', {}))} | {oneline(p.get('description'))} |"
            )
        L.append("")
    rb = op.get("requestBody")
    if rb:
        cts = rb.get("content", {})
        first = next(iter(cts.values()), {}) if cts else {}
        L.append(
            f"**Request body**{' (required)' if rb.get('required') else ''}: "
            f"{typ(first.get('schema', {}))} — content types: {', '.join(f'`{c}`' for c in cts)}"
        )
        if rb.get("description"):
            L.append("")
            L.append(rb["description"].strip())
        L.append("")
    resps = op.get("responses", {})
    if resps:
        L.append("| Status | Returns | Meaning |")
        L.append("|---|---|---|")
        for code, r in resps.items():
            cts = r.get("content", {})
            pref = cts.get("application/json") or next(iter(cts.values()), {}) if cts else {}
            L.append(f"| {code} | {typ(pref.get('schema', {})) if pref else ''} | {oneline(r.get('description'))} |")
        L.append("")
    return L


tag_files = {}
for tag in sorted(by_tag):
    ops = sorted(by_tag[tag], key=lambda x: (x[0], METHODS.index(x[1])))
    slug = f"infigo-api-{kebab(tag)}"
    tag_files[tag] = slug
    used = sorted(set().union(*(refs_in(o[2], set()) for o in ops)))
    n_dep = sum(1 for o in ops if o[2].get("deprecated"))
    L = [
        "---",
        f'title: "Infigo REST API — {tag} endpoints"',
        'source: "infigo-openapi"',
        f'url: "{UI_URL}"',
        'type: "api-ref"',
        f'date: "{fetched}"',
        f"tags: [api, openapi, rest, {kebab(tag)}]",
        'relevance: "high"',
        "---",
        "",
        f"# Infigo API — {tag}",
        "",
        "## Summary",
        "",
        f"{len(ops)} operation(s) tagged `{tag}` in the Infigo public OpenAPI 3.0 spec (build {build}, "
        f"fetched {fetched}). Base URL: `https://<your-storefront-host>/services/api`. "
        "Auth: Basic, API token as username, blank password — see [[infigo-api-auth-and-rate-limits]].",
    ]
    if tag_desc.get(tag):
        L += ["", tag_desc[tag].strip()]
    L += ["", "## Key takeaways", ""]
    for path, m, op, _ in ops:
        dep = " — **deprecated**" if op.get("deprecated") else ""
        L.append(f"- `{m.upper()} {path}` — {oneline(op.get('summary'))}{dep}")
    if n_dep:
        L.append(f"- {n_dep} of {len(ops)} operations are marked deprecated; prefer the non-deprecated / V2 alternative.")
    L += ["", "## Endpoints", ""]
    for o in ops:
        L += render_op(*o)
    L += ["## Related", ""]
    L.append("- [[infigo-api-auth-and-rate-limits]]")
    L.append("- [[infigo-api-schemas]] — schemas used here: " + ", ".join(f"`{u}`" for u in used))
    (out / f"{slug}.md").write_text("\n".join(L) + "\n", encoding="utf-8")

# ---------- schemas ----------
S = [
    "---",
    'title: "Infigo REST API — data schemas (components)"',
    'source: "infigo-openapi"',
    f'url: "{UI_URL}"',
    'type: "api-ref"',
    f'date: "{fetched}"',
    "tags: [api, openapi, schemas, models, dto]",
    'relevance: "high"',
    "---",
    "",
    "# Infigo API — schemas",
    "",
    "## Summary",
    "",
    f"All {len(schemas)} component schemas from the Infigo public OpenAPI spec (build {build}). "
    "Each heading is the schema name, so `grep -n '^### SchemaName'` jumps straight to it.",
    "",
    "## Key takeaways",
    "",
    "- Property tables list type, required, nullable, and the spec's own description.",
    "- Enums are listed inline in the Type column.",
    "",
    "## Schemas",
    "",
]
for name in sorted(schemas, key=str.lower):
    s = schemas[name]
    S.append(f"### {name}")
    S.append("")
    if s.get("description"):
        S.append(oneline(s["description"]))
        S.append("")
    for key in ("allOf", "oneOf", "anyOf"):
        if key in s:
            S.append(f"{key}: " + ", ".join(typ(x) for x in s[key]))
            S.append("")
    props = dict(s.get("properties", {}))
    for part in s.get("allOf", []):
        props.update(part.get("properties", {}))
    req = set(s.get("required", []))
    if props:
        S.append("| Property | Type | Req | Nullable | Description |")
        S.append("|---|---|---|---|---|")
        for pn, ps in props.items():
            S.append(
                f"| `{pn}` | {typ(ps)} | {'yes' if pn in req else ''} | {'yes' if ps.get('nullable') else ''} "
                f"| {oneline(ps.get('description'))} |"
            )
        S.append("")
    elif "enum" in s or s.get("type") not in (None, "object"):
        S.append("Type: " + typ(s))
        S.append("")
(out / SCHEMAS_FILE).write_text("\n".join(S) + "\n", encoding="utf-8")

# ---------- auth & rate limits (from the securityScheme description) ----------
auth = spec["components"]["securitySchemes"]["Authorization"]["description"]
auth = re.sub(r"^# .*\n", "", auth, count=1).strip()
A = [
    "---",
    'title: "Infigo REST API — authentication, rate limits, security"',
    'source: "infigo-openapi"',
    f'url: "{UI_URL}"',
    'type: "api-ref"',
    f'date: "{fetched}"',
    "tags: [api, auth, basic-auth, api-token, rate-limit, 429, security]",
    'relevance: "high"',
    "---",
    "",
    "# Infigo API — authentication and rate limits",
    "",
    "## Summary",
    "",
    "Verbatim from the `Authorization` security scheme in the OpenAPI spec. Every endpoint requires it.",
    "",
    "## Key takeaways",
    "",
    "- Token is issued per storefront by Infigo support (Zendesk ticket).",
    "- Basic auth: `Authorization: Basic base64(<token>:)` — token is the username, password empty.",
    "- Base URL: `https://<storefront-host>/services/api` (the spec server is `https://infigo.platform.url.com/services/api` placeholder).",
    "- Rate limit per token: default **50 requests / 10-second rolling window**; headers `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`; 429 carries `Retry-After` (seconds).",
    "- Pace ~1 request / 200 ms to stay under the default limit.",
    "",
    "## Source text",
    "",
    re.sub(r"^(#+) ", lambda m: "#" + m.group(1) + " ", auth, flags=re.M),
    "",
    "## Related",
    "",
    "- [[infigo-api-overview]]",
]
(out / "infigo-api-auth-and-rate-limits.md").write_text("\n".join(A) + "\n", encoding="utf-8")

# emit tag→(slug, count, summary list) for index building
json.dump(
    {t: {"slug": tag_files[t], "count": len(by_tag[t]),
         "dep": sum(1 for o in by_tag[t] if o[2].get("deprecated"))} for t in by_tag},
    open(out / "_tags.json", "w", encoding="utf-8"), indent=1,
)
print(len(by_tag), "tag files;", len(schemas), "schemas;", sum(len(v) for v in by_tag.values()), "ops")
