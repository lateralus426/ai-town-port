# Graph Report - .  (2026-05-07)

## Corpus Check
- 49 files · ~141,836 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 202 nodes · 318 edges · 17 communities
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 10 edges (avg confidence: 0.8)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- [[_COMMUNITY_Community 0|Community 0]]
- [[_COMMUNITY_Community 1|Community 1]]
- [[_COMMUNITY_Community 2|Community 2]]
- [[_COMMUNITY_Community 3|Community 3]]
- [[_COMMUNITY_Community 5|Community 5]]
- [[_COMMUNITY_Community 6|Community 6]]
- [[_COMMUNITY_Community 7|Community 7]]
- [[_COMMUNITY_Community 8|Community 8]]
- [[_COMMUNITY_Community 9|Community 9]]

## God Nodes (most connected - your core abstractions)
1. `toastOnError()` - 8 edges
2. `LayerContext` - 8 edges
3. `init()` - 7 edges
4. `HistoricalTimeManager` - 6 edges
5. `redrawGrid()` - 6 edges
6. `LayerContext` - 6 edges
7. `useSendInput()` - 5 edges
8. `useHistoricalValue()` - 5 edges
9. `levelPlaceNoVariable()` - 5 edges
10. `init()` - 5 edges

## Surprising Connections (you probably didn't know these)
- `onStartConversation()` --calls--> `toastOnError()`  [INFERRED]
  components/PlayerDetails.tsx → toasts.ts
- `onAcceptInvite()` --calls--> `toastOnError()`  [INFERRED]
  components/PlayerDetails.tsx → toasts.ts
- `onRejectInvite()` --calls--> `toastOnError()`  [INFERRED]
  components/PlayerDetails.tsx → toasts.ts
- `onLeaveConversation()` --calls--> `toastOnError()`  [INFERRED]
  components/PlayerDetails.tsx → toasts.ts
- `onMapPointerUp()` --calls--> `toastOnError()`  [INFERRED]
  components/PixiGame.tsx → toasts.ts

## Communities (17 total, 0 thin omitted)

### Community 0 - "Community 0"
Cohesion: 0.07
Nodes (29): centerCompositePane(), centerLayerPanes(), CompositeContext, getOldTileValue(), init(), initPixiApps(), initRadios(), initTiles() (+21 more)

### Community 1 - "Community 1"
Cohesion: 0.08
Nodes (24): centerLayerPanes(), CompositeContext, init(), initLevelLoader(), initPixiApps(), initRadios(), initTiles(), initTilesConfig() (+16 more)

### Community 2 - "Community 2"
Cohesion: 0.13
Nodes (10): DebugPath(), MessageInput(), onMapPointerUp(), onAcceptInvite(), onLeaveConversation(), onRejectInvite(), onStartConversation(), PositionIndicator() (+2 more)

### Community 3 - "Community 3"
Cohesion: 0.18
Nodes (6): Game(), waitForInput(), useServerGame(), HistoricalTimeManager, useHistoricalTime(), useWorldHeartbeat()

### Community 5 - "Community 5"
Cohesion: 0.19
Nodes (3): generate_level_file(), generate_preamble(), write_map_file()

### Community 6 - "Community 6"
Cohesion: 0.21
Nodes (3): download(), generate_preamble(), generate_sprite_file()

### Community 7 - "Community 7"
Cohesion: 0.38
Nodes (3): LayerContext, levelPlaceNoVariable(), onLevelDragEnd()

### Community 8 - "Community 8"
Cohesion: 0.33
Nodes (3): Player(), HistoryManager, useHistoricalValue()

### Community 9 - "Community 9"
Cohesion: 0.53
Nodes (4): undo_add_index_to_task(), undo_add_single_index_as_task(), undo_mark_task_end(), undo_mark_task_start()

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `LayerContext` connect `Community 7` to `Community 1`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `toastOnError()` (e.g. with `onStartConversation()` and `onAcceptInvite()`) actually correct?**
  _`toastOnError()` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `Community 0` be split into smaller, more focused modules?**
  _Cohesion score 0.07 - nodes in this community are weakly interconnected._
- **Should `Community 1` be split into smaller, more focused modules?**
  _Cohesion score 0.08 - nodes in this community are weakly interconnected._
- **Should `Community 2` be split into smaller, more focused modules?**
  _Cohesion score 0.13 - nodes in this community are weakly interconnected._