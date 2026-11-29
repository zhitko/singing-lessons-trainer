# Singing Lessons Trainer

Vladimir Zhitko and Boris Lobanov.

The vocal exercises are presented as audio files recorded by experienced vocal teachers. The proposed set of exercises relies to a large extent on the speech-level singing method developed by the well-known vocal teacher Seth Riggs. Training is based on lip and tongue trills, balancing vowel and consonant sounds, and sliding "sirens".

Singing Lessons Trainer plays a reference sung by a vocal teacher. You sing the same line. The app draws both pitch curves and scores melodic similarity and a tonal error. The bundle has 50 WAV lessons: vocal exercises, examples of musical singing, and three short song fragments. The app is not published on Google Play. Recordings stay on the device.

The full draft guide, with the file list and every setting, is `docs/user_guide_ch_en.md`. This screen shows the short text.

## Lessons

Three top folders in `data/patterns`, with the names stored on disk:

- `1 Useful  singing examples` (two spaces between Useful and singing)
- `2 Singing exercises`
- `3 Song examples`

Each lesson is a WAV file, mono, 8000 Hz. The file contains nucleus marks labeled `n`. The app opens WAV files only.

## How to practice

1. On the "Practice studio" home screen, press "Start singing". If autocalibration is on, stay quiet while the room noise is measured.
2. Open a folder and choose a WAV lesson. Filters: "All lessons", "New", "Improve" (best similarity under 90%), and "Mastered" (90% or higher).
3. The bundled mode is Play & Listen. Press the round "Press to start" button, listen to the reference, and sing the same line after the short beep. Recording stops when you go quiet.
4. "Listen to Yours" plays the last take. Automatic mode (recording starts on its own, with Pause and Play Reference) and the manual Record button are chosen in Settings.
5. Compare the curves. The reference is drawn in `#4B2A83`, and your take in `#D55E00`. Those colors are the same in the light and dark themes. The plot panel stays light in both.

## Scores

**Melodic Similarity** is the Pearson correlation of the aligned, normalized pitch curves, as a percent. A negative correlation is shown as 0. The arrow compares the take with the previous saved similarity.

**Tonal Error** sits beside it, also as a percent. It is the power mean of the absolute differences on those same curves, times 100.

<!-- Draft: the M_p formula is still waiting for confirmation by the method author. -->

**Draft.** The exact formula is still waiting for confirmation by the method author. The program now computes `M_p = (mean of |reference - you| raised to p) raised to 1/p` with `p = 3`. The percent on screen is `M_p × 100` and refers to the normalized contour. Change the exponent with "Tonal Error Power" (`tonalErrorPower` in the `[%General]` section of `settings.ini`).

## What stays on the device

The app needs the microphone. Recordings, scores, and settings stay on the device. A recording is deleted in "My recordings". "Delete user data" in Settings removes statistics and saved recordings. Details are in the in-app privacy notice.
