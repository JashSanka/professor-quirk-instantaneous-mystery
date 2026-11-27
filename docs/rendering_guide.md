# Rendering guide

## Local tools

The inspected working environment has Python 3.13.7, Manim Community Edition 0.22.1, and NumPy 2.5.5. Rendering needs FFmpeg and ffprobe, plus LaTeX (`latex`) and `dvisvgm` for `MathTex`. These system tools must be installed separately from `requirements.txt`.

Create an environment and install Python packages from the repository root:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Render an individual scene

Run from `revised/` so imports from `components.py` resolve:

```bash
cd revised
manim -qh scene1.py Scene1TheMysteryBegins
manim -qh scene2.py Scene2TheAverageSpeedTrap
manim -qh scene3.py Scene3SecantsBecomeTangents
manim -qh scene4.py Scene4UnderstandingTheLimit
manim -qh scene5.py Scene5RealLifeVelocity
manim -qh scene6.py Scene6TheFinalRevelation
```

The high-quality 720p/30 renders are written beneath `revised/media/videos/<scene>/720p30/`, matching the assembly script's paths. `-qh` is Manim's high-quality preset; the scene files configure the camera and frame dimensions.

## Render all six scenes

Run the six commands above in order. `revised/assemble_final.py` expects the exact scene render filenames under those directories; it does not render the scenes itself.

## Lightweight layout check

The project includes `revised/test_ui_fit.py`. Run it with a temporary media directory so the existing render/cache files remain untouched:

```bash
cd revised
manim -ql test_ui_fit.py TestUIFit --media_dir /tmp/professor-quirk-layout-check
```

In the current local environment, the six scene modules and shared component import successfully, but this lightweight Cairo render reaches frame capture and then fails with `TypeError: buffer is not long enough`. The render attempt did not write into the project tree. Treat a clean render on another supported environment as still needing confirmation.

## Assemble a new export safely

After all six renders exist, run:

```bash
cd revised
python assemble_final.py
```

The script writes `revised/build/Professor_Quirk_Rebuilt.mp4` and uses FFmpeg's no-overwrite option. It uses the earlier cleaned WAV named in the script. It does not overwrite the candidate in `output/` or the existing exports in `revised/`.
