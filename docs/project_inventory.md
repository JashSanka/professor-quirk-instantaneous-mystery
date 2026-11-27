# Project inventory

Audit performed on 2026-11-27 before GitHub configuration. The project currently contains 11,907 files including the local virtual environment; 1,513 files are outside `.venv/`. Most non-environment files are generated Manim media: 574 MP4s (including partial scene renders), 837 SVGs, and 57 TeX files, plus source, reports, and narration assets. The working tree occupies about 553 MB, including a roughly 345 MB `.venv/`.

## Important source and documentation

| Path | Role |
| --- | --- |
| `revised/scene1.py` … `revised/scene6.py` | Six current Manim scenes |
| `revised/components.py` | Professor Quirk, dialogue panel, colors, layout helpers |
| `revised/test_ui_fit.py` | Short layout-check scene |
| `revised/assemble_final.py` | FFmpeg assembly of the six scene renders and earlier cleaned WAV |
| `revised/voiceover_timing_report.txt` | Earlier line-level timing report |
| `legacy/source_files/` | Five archived original source files |
| `legacy/ORIGINALS_MANIFEST.txt` | SHA-256 hashes for all ten files moved into `legacy/` |
| `PROJECT_LAYOUT.md` | Existing organization note |

The active revised sources import `manim` and NumPy; `components.py` uses NumPy. The archived sources import `manimx`, which is not available in the current environment. No custom image or font files were found. Scene equations use `MathTex`, so a LaTeX installation with `latex` and `dvisvgm` is needed. FFmpeg and ffprobe are used by the assembly workflow.

## Narration and synchronization

Project audio files:

| Path | Format / duration | Notes |
| --- | --- | --- |
| `revised/final voice.m4a` | AAC, about 329.92 s | Audio asset already in the project |
| `revised/Professor_Quirk_Voiceover_Cleaned.wav` | PCM 44.1 kHz, about 329.96 s | Referenced by the existing assembly script and earlier report |
| `revised/Professor_Quirk_Voiceover_Cleaned_NewVoice.wav` | PCM 44.1 kHz, about 328.04 s | Produced from the newer Desktop `final voice.mp3` |

The newer MP3 itself is outside the project and was not copied. No word timestamp JSON, caption file, or newer alignment data was found. The timing report is for the earlier narration. See `docs/audio_synchronization.md` before describing a video as synchronized.

## Video exports

All five top-level candidate exports are H.264, 1280×720 at 30 FPS. The four with audio use AAC mono at 44.1 kHz.

| Candidate | Duration | Size | Audio | Notes |
| --- | ---: | ---: | --- | --- |
| `output/Professor_Quirk_Final.mp4` | 331.10 s | 16,410,065 bytes | AAC | Exact copy of the latest cleaned-voice export; likely release candidate, timing caveat applies |
| `revised/Professor_Quirk_Final_CleanedVoice.mp4` | 331.10 s | 16,410,065 bytes | AAC | Same bytes as the output copy |
| `revised/Professor_Quirk_Final.mp4` | 331.10 s | 15,708,659 bytes | AAC | Earlier final export |
| `revised/Professor_Quirk_Final_NewVoice.mp4` | 342.61 s | 15,411,660 bytes | AAC | Untrimmed newer narration; final frame held to audio end |
| `revised/Professor_Quirk_Silent.mp4` | 331.10 s | 9,438,726 bytes | None | Six scene renders concatenated without audio |

No candidate's sentence-level synchronization was independently verified during this repository audit. `output/Professor_Quirk_Final.mp4` is the most likely release candidate because it mirrors the latest user-requested cleaned-voice export; it should not be represented as verified synchronized.

The older files `legacy/older_video_exports/Video 1.mp4` through `Video 5.mp4` are preserved historical exports, not complete-episode candidates. The scene renders are under `revised/media/videos/scene1/` through `scene6/`; Manim test and partial-render outputs are also present in `media/` and `revised/media/`.

### Scene and historical renders

| Path | Duration | Video | Audio |
| --- | ---: | --- | --- |
| `revised/media/videos/scene1/720p30/Scene1TheMysteryBegins.mp4` | 39.900 s | H.264, 1280×720, 30 FPS | none |
| `revised/media/videos/scene2/720p30/Scene2TheAverageSpeedTrap.mp4` | 61.000 s | H.264, 1280×720, 30 FPS | none |
| `revised/media/videos/scene3/720p30/Scene3SecantsBecomeTangents.mp4` | 78.100 s | H.264, 1280×720, 30 FPS | none |
| `revised/media/videos/scene4/720p30/Scene4UnderstandingTheLimit.mp4` | 80.133 s | H.264, 1280×720, 30 FPS | none |
| `revised/media/videos/scene5/720p30/Scene5RealLifeVelocity.mp4` | 43.433 s | H.264, 1280×720, 30 FPS | none |
| `revised/media/videos/scene6/720p30/Scene6TheFinalRevelation.mp4` | 28.533 s | H.264, 1280×720, 30 FPS | none |
| `revised/media/videos/test_ui_fit/720p30/TestUIFit.mp4` | 5.700 s | H.264, 1280×720, 30 FPS | none |
| `media/videos/test_manim/480p15/FirstAnimation.mp4` | 5.000 s | H.264, 854×480, 15 FPS | none |

The five legacy files are H.264, 1280×720, 30 FPS with AAC audio: Video 1 (43.1 s, 2,430,868 bytes), Video 2 (41.2 s, 2,307,223 bytes), Video 3 (51.7 s, 2,625,232 bytes), Video 4 (52.8 s, 2,879,823 bytes), and Video 5 (36.8 s, 3,468,862 bytes). Their filenames and durations alone do not establish a scene mapping.

## Hidden files and Git state

No Git metadata directory exists at the project root, so there are no existing branches, remotes, commits, or tracked-file list to preserve. The only hidden project entry is `.venv/` (including its own `.gitignore`); no second repository was found. Git was not initialized. The local Python bytecode caches are generated files.
