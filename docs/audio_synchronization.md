# Audio and synchronization assets

## Files present

- `revised/final voice.m4a`: AAC audio, about 329.92 seconds.
- `revised/Professor_Quirk_Voiceover_Cleaned.wav`: 44.1 kHz PCM, about 329.96 seconds; this is the WAV referenced by the existing assembly script and earlier timing report.
- `revised/Professor_Quirk_Voiceover_Cleaned_NewVoice.wav`: 44.1 kHz PCM, about 328.04 seconds; made from the newer Desktop `final voice.mp3` by trimming the opening and ending sections detected around quiet gaps.
- `revised/voiceover_timing_report.txt`: a line-level timing report for the earlier narration.

The newer `final voice.mp3` remains on the user's Desktop and is not in this project directory. No word-level timestamp JSON, standalone subtitle file, or new-narration alignment file was found. No scene timing was changed during the repository preparation.

## Video audio variants

`output/Professor_Quirk_Final.mp4` is byte-identical to `revised/Professor_Quirk_Final_CleanedVoice.mp4`: the six-scene silent render combined with the newer trimmed WAV, followed by about three seconds of silence to fill the video duration. `revised/Professor_Quirk_Final_NewVoice.mp4` contains the untrimmed newer narration and a held final video frame. `revised/Professor_Quirk_Final.mp4` is an earlier export; the project does not include machine-verifiable line alignment for every version.

The latest cleaned-voice export is the most likely release candidate because it is the newest requested integration and is copied to `output/`. Its subtitle and animation timing has **not** been independently verified against the newer narration. Do not describe it as fully synchronized without a separate alignment and playback review.

## Rebuilding

`revised/assemble_final.py` currently uses `Professor_Quirk_Voiceover_Cleaned.wav`, not the newer cleaned WAV. It writes a separate, non-overwriting export under `revised/build/`. Changing the narration source requires validating the resulting sentence-by-sentence synchronization; matching total duration is not sufficient.
