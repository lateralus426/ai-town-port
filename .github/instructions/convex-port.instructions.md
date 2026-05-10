---
applyTo: "**/convex/**,**/*.ts,**/*.tsx"
---

# Convex → Python porting conventions

- `Id<"tableName">` → Python `int` or `uuid.UUID`
- Convex `v.object({...})` validators → Python `@dataclass` with field types
- `ctx.db.insert()` / `ctx.db.patch()` → methods on a Python `GameState` object
- Convex scheduled functions → Python `threading.Timer` or a simple tick counter
- Real-time subscriptions → snapshot state passed each frame