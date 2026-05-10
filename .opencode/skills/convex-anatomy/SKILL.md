---
name: convex-anatomy
description: >
  Convex BaaS type mappings to Python. Use when analyzing ./ai-town source
  to understand schema validators, mutation signatures, and query patterns.
---

# Convex → Python type map

| Convex | Python |
|---|---|
| `Id<"table">` | `int` or `uuid.UUID` |
| `v.string()` | `str` |
| `v.number()` | `float` |
| `v.boolean()` | `bool` |
| `v.array(v.string())` | `list[str]` |
| `v.object({...})` | `@dataclass` |
| `v.optional(v.string())` | `str \| None` |

# Convex patterns → Python equivalents

| Convex pattern | Python equivalent |
|---|---|
| `ctx.db.insert("table", data)` | `manager.add(entity)` |
| `ctx.db.patch(id, fields)` | `manager.update(id, **fields)` |
| `ctx.db.get(id)` | `manager.get(id)` |
| `useQuery(api.table.list)` | snapshot list passed each frame |
| Scheduled function | `threading.Timer` or tick counter |
| Optimistic update | No equivalent — flag as risk |