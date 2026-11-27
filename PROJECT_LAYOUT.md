# Professor Quirk project layout

This note describes the current working files and the organization applied on 2026-11-27. No scene source, media, render, or audio content was deleted or edited. The assembly script was updated to write to a separate build path and refuse to overwrite an existing export.

## Main folders

```text
.
├── README.md
├── PROJECT_LAYOUT.md
├── requirements.txt
├── .gitignore
├── docs/
│   ├── project_overview.md
│   ├── mathematical_concepts.md
│   ├── rendering_guide.md
│   ├── audio_synchronization.md
│   └── project_inventory.md
├── output/
│   └── Professor_Quirk_Final.mp4
├── revised/
│   ├── scene1.py … scene6.py
│   ├── components.py
│   ├── assemble_final.py
│   ├── voiceover_timing_report.txt
│   ├── audio and video exports
│   └── media/
│       ├── videos/scene1 … scene6/720p30/  (six Manim scene renders)
│       ├── videos/test_ui_fit/             (UI test render)
│       └── Tex/ and texts/                 (Manim-generated assets)
├── legacy/
│   ├── source_files/                       (older root-level Manim sources)
│   ├── older_video_exports/                (Video 1.mp4 … Video 5.mp4)
│   └── ORIGINALS_MANIFEST.txt              (SHA-256 verification)
├── media/                                  (older Manim test output/cache)
└── .venv/                                  (local Python environment)
```

## Current revised source set

The six files in `revised/` are the latest separated Manim scene sources. They share character and dialogue-panel components from `revised/components.py`. `revised/assemble_final.py` joins the six renders under `revised/media/videos/` and uses the earlier cleaned WAV stored in `revised/`. It now writes a new file under `revised/build/` and refuses to overwrite an existing export.

The old root-level sources (`scene1.py`–`scene4.py` and `scene5_and_6.py`) and the five files named `Video 1.mp4`–`Video 5.mp4` were moved into `legacy/` without changing their contents. Their SHA-256 hashes are recorded in `legacy/ORIGINALS_MANIFEST.txt`. No active references to their former root paths were found.

## Final and intermediate exports

`output/Professor_Quirk_Final.mp4` is an exact byte-for-byte copy of the latest user-requested cleaned-voice export, `revised/Professor_Quirk_Final_CleanedVoice.mp4`. The source export remains in place. The copy was verified by SHA-256.

Other exports remain in `revised/` because they are distinct project outputs and were not discarded:

| File | Contents | Duration |
| --- | --- | ---: |
| `Professor_Quirk_Final.mp4` | Existing earlier final with audio | 331.10 s |
| `Professor_Quirk_Final_NewVoice.mp4` | Silent scene sequence with the untrimmed new voice; final frame held to audio end | 342.61 s |
| `Professor_Quirk_Final_CleanedVoice.mp4` | Silent scene sequence with the newer cleaned voice | 331.10 s |
| `Professor_Quirk_Silent.mp4` | Six scenes with no audio | 331.10 s |

These files have not been altered by the organization. The final copy is based on the most recent user-requested export; this note does not claim that the newer narration was re-aligned to the scene animations.

## Audio and synchronization assets

Audio files present in `revised/`:

- `final voice.m4a` — AAC audio, about 329.92 s.
- `Professor_Quirk_Voiceover_Cleaned.wav` — 44.1 kHz PCM, about 329.96 s; referenced by the existing assembly script.
- `Professor_Quirk_Voiceover_Cleaned_NewVoice.wav` — 44.1 kHz PCM, about 328.04 s; generated from the newer Desktop `final voice.mp3` by trimming the detected opening and ending Auphonic sections.
- `voiceover_timing_report.txt` — existing line-level report for the earlier narration.

No word-level timestamp JSON or standalone subtitle/caption file was found in the project. The newer Desktop MP3 is outside the project directory and was not moved. The six revised scene renders are H.264, 1280×720, 30 FPS.

## GitHub preparation

The root `.gitignore` excludes local environments, caches, and generated MP4s. It does not exclude narration files, source code, reports, or documentation. The release candidate stays available in `output/` locally and is intended for a GitHub Release asset. No Git repository was initialized; the directory currently has no branches or remotes.

## Preserved generated files

The root `media/` and `revised/media/` folders contain Manim render outputs and generated TeX/text assets. No separate project image or font asset directory was found. These media folders were left in place because they include the scene renders and are referenced by the existing render/assembly workflow. The local `.venv/` and Python cache folders were also left untouched.
