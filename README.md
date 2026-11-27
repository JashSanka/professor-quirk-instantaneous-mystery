# Professor Quirk and the Mystery of Instantaneous Speed

An educational Manim animation that introduces instantaneous speed through average rates of change, secant lines, limits, and the derivative from first principles.

## Project overview

Professor Quirk is an animated inventor who builds an “Instant-O-Meter” and discovers that average speed over an interval cannot reveal velocity at one exact instant. The six scenes move from that puzzle to a graphical and algebraic derivation, then apply the result to a position-time model.

### Scenes

1. **The Mystery Begins** — the machine reports average speed but cannot answer an instantaneous-speed question.
2. **The Average Speed Trap** — distinguishes average speed, average velocity, and an interval from a single instant.
3. **Secants Become Tangents** — uses points on (f(x)=x^2) to show secant slopes approaching the tangent slope.
4. **Understanding the Limit** — derives (f'(2)=4) from first principles and explains why (h) approaches zero rather than being set to zero in the original fraction.
5. **Real-Life Velocity** — applies the derivative to (s(t)=t^2), giving (v(t)=2t) and (v(2)=4\,\text{m/s}).
6. **The Final Revelation** — returns the result to the Instant-O-Meter and summarizes the idea of a derivative as a rate of change.

The Professor Quirk character, dialogue panel, palette, and shared layout helpers are implemented in `revised/components.py`. The scene sources are the six files in `revised/`.

## Mathematical concepts

- Average rate of change and average speed versus average velocity
- Secant lines and their slopes
- Tangent lines as limits of secants
- Limits and the derivative from first principles
- Instantaneous velocity from a position-time function

See [the mathematical concepts guide](docs/mathematical_concepts.md) and [project overview](docs/project_overview.md).

## Repository structure

```text
.
├── README.md
├── requirements.txt
├── .gitignore
├── PROJECT_LAYOUT.md
├── docs/                     # Project, math, rendering, audio and inventory notes
├── legacy/                   # Archived root-level source files and older exports
├── media/                    # Earlier Manim test output/cache
├── output/                   # Local release candidate (excluded from Git)
└── revised/                  # Current Manim sources, assets, scene renders and audio
```

The detailed inventory and known gaps are recorded in [docs/project_inventory.md](docs/project_inventory.md). The archived source files import `manimx`, which is not installed in the current environment; they are preserved as historical material. The maintained six-scene source set is under `revised/` and imports Manim Community Edition.

## Requirements and installation

The working environment was inspected with Python 3.13.7, Manim Community Edition 0.22.1, and NumPy 2.5.5. The Python dependencies are listed in `requirements.txt`. Scene rendering also requires FFmpeg/ffprobe and a LaTeX installation with `latex` and `dvisvgm`; these are system tools and are not installed by pip. The current files use Manim's regular text and MathTex objects; no project-specific font files were found.

On macOS, from the repository root:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Install FFmpeg and a TeX distribution separately, and confirm `ffmpeg`, `ffprobe`, `latex`, and `dvisvgm` are available on `PATH`.

## Render scenes

Run Manim from `revised/` so the local `components.py` import resolves. Example:

```bash
cd revised
manim -qh scene1.py Scene1TheMysteryBegins
```

Scene commands:

```bash
manim -qh scene1.py Scene1TheMysteryBegins
manim -qh scene2.py Scene2TheAverageSpeedTrap
manim -qh scene3.py Scene3SecantsBecomeTangents
manim -qh scene4.py Scene4UnderstandingTheLimit
manim -qh scene5.py Scene5RealLifeVelocity
manim -qh scene6.py Scene6TheFinalRevelation
```

Manim writes scene renders and caches beneath `revised/media/`. To run the existing short layout check without touching that directory, see [the rendering guide](docs/rendering_guide.md).

## Assemble a new video

After rendering all six scenes, run:

```bash
cd revised
python assemble_final.py
```

The script joins the six scene renders in order with FFmpeg and the existing `Professor_Quirk_Voiceover_Cleaned.wav`. It writes a **new** `revised/build/Professor_Quirk_Rebuilt.mp4` and refuses to overwrite an existing file. It does not use the newer cleaned-voice WAV. Details and limitations are in [the audio synchronization guide](docs/audio_synchronization.md).

## Final video and GitHub Release

The likely release candidate is `output/Professor_Quirk_Final.mp4`. It is an exact copy of the latest cleaned-voice export and remains available locally. MP4 files are excluded from normal Git commits; upload the chosen final MP4 manually as an asset when creating a GitHub Release. No release has been created, so there is no release URL yet. The candidate comparison and synchronization caveat are documented in the inventory and audio guide.

## Credits

The project uses Manim Community Edition, NumPy, FFmpeg, and LaTeX/dvisvgm. The project files do not record individual contributor or third-party asset credits. Add appropriate credits and choose a license before public distribution; no license is inferred here.
