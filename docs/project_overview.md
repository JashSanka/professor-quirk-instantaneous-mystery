# Project overview

## Purpose

“Professor Quirk and the Mystery of Instantaneous Speed” is a six-scene educational animation about how calculus describes the rate of change at one instant. A cartoon inventor's failed Instant-O-Meter gives the lesson its motivating question.

## Character and implementation

The Professor Quirk character, the Instant-O-Meter, dialogue panel, reusable colors, and screen-fitting helpers are defined together in `revised/components.py`. The six current scenes are separate Manim `Scene` classes in `revised/scene1.py` through `revised/scene6.py`. Their order and render filenames are listed in `revised/assemble_final.py`.

## Scene outline

| Scene | Question or idea |
| --- | --- |
| 1 — The Mystery Begins | Why does average speed fail to answer a question about one instant? |
| 2 — The Average Speed Trap | What information is represented by an interval average? |
| 3 — Secants Become Tangents | How do secant slopes approach a tangent slope? |
| 4 — Understanding the Limit | How does the difference quotient give the derivative at (x=2)? |
| 5 — Real-Life Velocity | How does the derivative of position give instantaneous velocity? |
| 6 — The Final Revelation | How does the result solve the original machine's problem? |

## Layout

- `revised/` contains the current source, assembly script, narration variants, report, and Manim media output.
- `output/` contains a local copy of the likely release candidate.
- `legacy/` contains older root-level source files and earlier video exports, with hashes in `legacy/ORIGINALS_MANIFEST.txt`.
- Root `media/` contains a small earlier Manim test render and generated files.
- `.venv/` is the local environment and should not be shared or committed.

See `docs/project_inventory.md` for an asset inventory and video comparison.
