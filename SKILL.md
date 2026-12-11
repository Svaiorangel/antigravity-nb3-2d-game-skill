---
name: antigravity-nb3-2d-game
description: Build 2D and 2.5D animated games in Google Antigravity using Nano Banana 3 transparent RGBA sprites, walk-cycle sprite sheets, parallax layers, and state-machine animation specs. Use when the user asks to create a 2D game, generate game sprites or sprite sheets with Nano Banana 3, animate 2D characters in Antigravity, slice or verify transparent PNG game assets, or write an Antigravity game brief.
---

# antigravity-nb3-2d-game

End-to-end workflow for designing, generating, verifying, and coding 60 FPS 2D or 2.5D animated games in Google Antigravity using built-in Nano Banana 3 (`gemini-nano-banana-3`) image generation without external API keys or manual masking.

## When to Use

- Building a 2D or 2.5D browser, Phaser, Godot, or HTML5 Canvas game inside Google Antigravity
- Generating consistent character turnarounds, pose-anchored animation frames, or horizontal walk-cycle sprite sheets with Nano Banana 3
- Auditing, tight-trimming, slicing, or converting AI-generated PNG sprites into production RGBA WebP game assets
- Decomposing key art into aligned 2.5D parallax background layers
- Drafting a `BRIEF.md` or `gameSpec.json` contract for autonomous Antigravity agent or `/swarm` execution

## Steps

### 1. Lock Visual Reference Boards Before Writing Code

Jumping straight into game code causes camera angle, palette, and character proportions to drift across assets. Lock two reference images in the workspace first:

- **Master Character (`character_master.png`):** Generate one full-body character in a relaxed three-quarter or side idle pose on a plain light neutral background using the formula: `Role + Silhouette + 2-3 Named Colors + 3-4 Signature Marks + Pose + Art Style + Plain Background`.
- **World & Palette Board (`world_board.jpg`):** Generate a 3-biome or stage mood board establishing floor perspective, lighting direction, and relative boss/enemy scale.

Pass `character_master.png` as the visual reference (`ImagePaths` in Antigravity) for every subsequent pose, turnaround, gear swap, or enemy style match.

### 2. Choose the Right 2D Animation Pipeline

Select one primary asset strategy based on the game genre:

- **Pose-Anchored Individual RGBA PNGs (Default for 2D/2.5D Action & Combat):** Generate each key pose (`idle`, `walk_1..4`, `jump`, `windup`, `slash`, `hit`) as a separate transparent PNG referencing `character_master.png`. Best when actors and props require independent Y-sorting and tight hitboxes.
- **Horizontal Sprite Sheet Grid (Fast Prototyping & Side-Scrollers):** Generate a 4-frame or 8-frame cycle in one horizontal row of equal square cells. Half the prompt must specify grid geometry: cell count, uniform scale, shared foot baseline, and generous inner padding so limbs never touch cell edges.
- **Layered Cutout / Parallax Decomposition (Menus, Tower Defense, Visual Novels):** Generate full painted scenes first, then decompose into named back-to-front layers using high thinking mode so hidden background regions are cleanly inpainted.

### 3. Prompt Nano Banana 3 for Clean Native Alpha

Request true transparency explicitly in every in-engine asset prompt:

- Include `"fully transparent background, PNG with alpha, no ground, no cast shadow, no border, no text"`.
- Paste the style block (brushwork, line weight, palette, lighting angle) verbatim across every asset call so the fortieth sprite matches the first.
- For pixel-art games, Nano Banana 3 outputs high-resolution pixel-style art (around 1K) rather than a native 32x32 grid. Add `"hard pixel edges, no anti-aliasing, 1-pixel dark outline"` and downscale with nearest-neighbor interpolation.
- If a sprite sheet returns with a white band behind the frames, run a single edit pass: `"Remove the white band behind the sprites so everything outside the characters is fully transparent. Keep characters, pixels, sizes, and positions identical. Change nothing else."`

### 4. Audit Alpha Bytes, Tight-Trim, and Slice

Never trust a `.png` file extension without inspecting its pixel data. Run `scripts/verify_and_trim_sprites.py` on generated assets:

```bash
python3 scripts/verify_and_trim_sprites.py ./raw_sprites ./public/assets/sprites --alpha-threshold 16 --webp
```

Verify that every sprite passes PNG header `color_type == 6` (8-bit RGBA), `alpha == 0` ratio over 10%, and tight-trimming on `alpha >= 16` with bottom-center foot pivot coordinates saved to `sprite_manifest.json`. For horizontal strips, pass `--cols 4` (or `--cols 8`).

### 5. Build Against a Decoupled Spec and State Machine

- **Single Spec Contract:** Centralize movement speeds, frame durations (ms), hitboxes, and depth bounds in `src/gameSpec.json` (from `assets/gameSpec.template.json`).
- **Deterministic Animation State Machine:** Model actions as explicit `idle -> walk -> windup -> active -> recovery` transitions with an input buffer so rapid clicks never freeze the swing.
- **Grounded 2.5D Floor Lock:** Keep distant sky parallax slower above `horizonY` (`0.25x`), lock the walkable floor and solid props to `1.0x` camera scroll, and draw actors sorted by ascending foot `z`.
- **Autonomous Antigravity Build:** Populate `BRIEF.md` from `assets/BRIEF_TEMPLATE.md` for coordinated Antigravity build execution.

## Gotchas

- **Forbidden words in transparency prompts:** Never write `"checkerboard"`, `"white background"`, `"solid background"`, `"floor"`, or `"table"` when asking for transparent sprites.
- **Single-call multilayer limits in Antigravity:** Generate the opaque 16:9 backdrop once, then generate each prop and character pose as an individual RGBA PNG call.
- **API layer-split MIME mismatch:** For REST/SDK layer splits, keep `imageConfig.background` as `"AUTO"` with `"IMAGE_PNG"` output and skip intermediate `part.thought` frames.
- **Back-view markings:** State explicitly which front emblems are hidden from behind on turnaround sheets.
- **Grid registration drift:** Always slice and re-anchor each frame's bottom-center foot pivot instead of assuming uniform `width / N` UV offsets.
