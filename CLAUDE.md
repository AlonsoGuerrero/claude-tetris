# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Vanilla JS Tetris (HTML5 Canvas). No dependencies, no `package.json`, no build, no tests, no linter. UI text and README are in Spanish.

Run: open `index.html` directly, or serve statically (`python3 -m http.server 8000`) and visit `http://localhost:8000`.

## Architecture

Three files; all logic lives in `game.js` (loaded via a plain `<script>` tag, strict mode, global script scope — no modules).

- **State is module-level mutable globals** (`board`, `current`, `next`, `score`, `lines`, `level`, `paused`, `gameOver`, `dropInterval`, `animId`, …), all (re)initialised in `init()`. Functions like `collide()` read `board` directly rather than taking it as a parameter.
- **Board** is a `ROWS×COLS` matrix of `0` or a color/piece index 1–7. `COLORS` and `PIECES` are indexed by the same 1–7 type id (index 0 is `null`), and the id doubles as the cell value inside piece shapes.
- **Game loop**: `loop(ts)` on `requestAnimationFrame` accumulates `dropAccum` and gravity-steps the piece when it exceeds `dropInterval`. Input is handled separately in a `keydown` listener that mutates `current` immediately (no DOM-driven redraw; `draw()` runs every frame).
- **Piece lifecycle**: `lockPiece()` = `merge()` → `clearLines()` → `spawn()`. `spawn()` promotes `next` to `current`, and calls `endGame()` if the new piece collides at spawn.
- Pause/game-over share the `#overlay` element (`overlayTitle`/`overlayScore` text swapped); pause cancels the rAF and resumes by resetting `lastTime` and calling `loop` again.

## Gotchas

- `COLS`, `ROWS`, `BLOCK` in `game.js` must match the `<canvas id="board">` `width`/`height` in `index.html` (`COLS*BLOCK` × `ROWS*BLOCK`, currently 300×600). The next-piece canvas is a fixed 120×120 (4×4 cells at 30px) and uses a hardcoded `NB = 30`.
- Scoring/speed: `LINE_SCORES[cleared] * level`; soft drop +1/cell, hard drop +2/cell; level = `floor(lines/10)+1`; `dropInterval = max(100, 1000 - (level-1)*90)`.
- Rotation (`tryRotate`) is clockwise only, with simple horizontal kicks `[0,-1,1,-2,2]`; no SRS, no bag randomizer (`randomPiece` is uniform random).
- When `tryRotate` is the only path that sets `current.shape`, shapes are copied in `randomPiece` (`PIECES` templates must not be mutated).
