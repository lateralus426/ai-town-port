---
mode: agent
description: Port a Convex entity (table + mutations) to a Python dataclass + state manager
tools: [search/codebase, read_file, write_file, run_command]
---

Port the Convex entity `${input:entityName:Name of the Convex table/entity}` to Python.

## Phase 1 – Analyze source
1. Find the Convex schema definition for `${input:entityName}`
2. Find all `mutation` and `query` functions that operate on it

## Phase 2 – Generate Python
1. Create a `@dataclass` with matching fields and Python types
2. Create a `${input:entityName}Manager` class with equivalent add/update/remove/query methods
3. Write to `src/entities/${input:entityName|lower}.py`

## Phase 3 – Validate
- Ensure no Convex imports remain
- Check all field types are raylib-compatible (use `rl.Vector2` for positions)