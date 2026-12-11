# Game Build Brief (Google Antigravity + Nano Banana 3)

## 1. Core Concept & Visual Direction
- **Title:** [Game Title]
- **Genre & Camera:** [e.g., 2.5D side-view action / 2D platformer]
- **Art Style Block (paste verbatim in every prompt):** `[Hand-painted cel-shaded 2D illustration, bold dark ink outlines, warm top-left rim light, cohesive palette]`

## 2. Phase 1: Reference Boards (Lock First)
1. `character_master.png` - Hero full-body idle reference on a plain neutral background (list 3-4 signature marks).
2. `world_board.jpg` - 16:9 stage color script and enemy silhouette scale chart.

## 3. Phase 2: Native RGBA Sprite Roster
Generate each sprite referencing `character_master.png` with `"fully transparent background, PNG with alpha, no ground, no cast shadow, no text"`:
- **Hero Poses:** `hero_idle`, `hero_walk_01..04`, `hero_jump`, `hero_windup`, `hero_attack`, `hero_hit`
- **Enemies & Props:** `enemy_idle`, `enemy_attack`, `prop_lantern`, `prop_crate`
- **Opaque Backdrops (16:9 JPG):** `stage_01_bg.jpg`

## 4. Phase 3: Verification & Architecture
- Run `python3 scripts/verify_and_trim_sprites.py` to enforce `color_type == 6`, `alpha == 0 > 10%`, tight-trim on `alpha >= 16`, and lossless RGBA `.webp` output.
- Centralize physics and frame timings in `src/gameSpec.json` and build a 60 FPS HTML5 2D Canvas + Web Audio loop.
