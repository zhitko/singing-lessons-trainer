# User Guide. Singing Lessons Trainer

Draft. Application version 0.1.0.

Authors: Vladimir Zhitko and Boris Lobanov.

This guide is for the desktop and Android builds. There is no Google Play package yet, and there is no separate download page. The pictures in `docs/screenshots/` are captures of an older interface, so this guide does not use them. Where a picture belongs, the text has a marker `[Screenshot: ...]`.

The in-app menu item "User Guide" opens the short text `docs/quick_guide_ch_en.md`. The full draft is this file.

## Contents

1. [Preface](#1-preface)
2. [Getting started](#2-getting-started)
3. [Exercise library](#3-exercise-library)
4. [Results and metrics](#4-results-and-metrics)
5. [Settings](#5-settings)
6. [Themes](#6-themes)
7. [Practice tips and troubleshooting](#7-practice-tips-and-troubleshooting)
8. [Planned features](#8-planned-features)

## 1. Preface

Singing Lessons Trainer is for vocal practice. You listen to a reference sung by a teacher, sing the same line, and see both pitch curves. The app scores melodic similarity and a tonal error.

The vocal exercises are presented as audio files recorded by experienced vocal teachers. The proposed set of exercises relies to a large extent on the speech-level singing method developed by the well-known vocal teacher Seth Riggs. Training is based on lip and tongue trills, balancing vowel and consonant sounds, and sliding "sirens".

The bundled set has 50 lessons: vocal exercises, examples of musical singing, and three short song fragments. Folder and file names are kept as they were recorded, including spaces and spelling.

[Screenshot: Practice studio home, Start singing, the three practice figures, and the repertoire ring]

## 2. Getting started

### Install

The app needs a microphone and audio output. On Android it requires Android 8 or newer and the package `by.intoncore.singinglessonstrainer`. The first launch asks for microphone permission.

How to run a build you already have:

- Windows. Unzip the archive into a folder you can write to, then run `SingingLessonsTrainer.exe`. Settings, statistics, and recordings stay in that folder: `settings.ini`, `statistics.json`, `data/patterns`, `data/records`.
- Linux, AppImage. Mark the file executable and run it. If the folder that holds the image is writable, data is copied to `by.intoncore/SingingLessonsTrainer` next to the image. If that folder is read-only, the app uses the Qt system data directory.
- Linux and macOS, a local build. Data is stored in `by.intoncore/SingingLessonsTrainer` next to the executable.
- Android. Data stays in this package's private storage. Practice does not need a network connection, and recordings are not uploaded.

Building from source is described in `README.md`. On the first AppImage launch the app copies `settings.ini` and `data/patterns` when those copies are not there yet.

### Home screen

The window title on this screen is "Practice studio".

- A chip with the language title. The bundled text is `Singing Lessons`. It comes from the Language Title setting, not from the translation of the buttons.
- "Find your voice" and the line "Listen closely. Sing freely. Grow with every take."
- The "Start singing" button. It opens the lesson library.
- The "Your practice" block:
  - "Melodic similarity" is the average of saved attempts, as a rounded percent. Lessons you have not sung yet are left out of that average. Each lesson keeps its last five attempts.
  - "Lessons mastered" is how many lessons have a best similarity of 90% or higher.
  - "Lessons explored" is how many lessons you have sung, and how many WAV lessons are in the library. In the bundled set the second number is 50.
- The "Build your repertoire" card. The ring is the share of lessons you have opened and sung at least once. It is the share of lessons tried, and the average similarity is the other figure. "Open library" goes to the same place as "Start singing".

If "Autocalibrate before recording" is on (it is on in the bundled settings), opening the library shows the "VAD Calibration" dialog. Stay quiet. The length comes from "Calibration Duration (ms)": the bundled value is 1000 ms, so the dialog says one second. For Hybrid AND and Hybrid OR the dialog names twice that time, because both detectors are calibrated one after the other.

### Navigation

The bottom bar, when "Show Navigation Menu" is on and the window is narrow:

- Home
- Library
- Recordings
- Settings

On a wide window the same sections sit in a rail on the left. The menu button opens a drawer. The drawer has the same sections, plus "User Guide", "Privacy Policy", "Open-source licences", and a "Dark Mode" switch. While a lesson is open, the menu has "Advanced": the detailed curve view. On a computer, not on Android, it also has "Open": pick a WAV and use it in place of a microphone take. The dialog title is "Open test file", and it starts in `data/test`. That folder is empty in the lesson set. You can put your own WAV files there.

Back returns to the previous screen. Choosing the current tab again returns to the first page of that section.

### Choosing a lesson

[Screenshot: lesson library with the three top folders of the bundled set]

The screen title is "Lesson library". The headings are "What will you sing today?" and "Choose a vocal exercise or a song to begin." Folder search uses the placeholder "Search categories". On a wide window, folders and lessons sit side by side.

A folder opens the WAV list. The list title is the folder name as stored on disk. Under it are the lesson count, the "Search lessons" field, and the filters:

- "All lessons"
- "New": no best similarity yet
- "Improve": best similarity under 90%
- "Mastered": best similarity of 90% or higher

Subfolders collapse and expand. A subfolder row shows how many of its lessons already have a result. A file row shows a status from the best similarity: "Not practiced yet", "Failure" (above 0 and below 20), "Bad" (from 20), "Medium" (from 40), "Good" (from 70), "Excellent" (from 90). Tapping a file opens the lesson.

The lesson title is the text inside the first parentheses of the file name, when parentheses are present. That is how "Staccato" and "Legato Arpeggio" become the title. Without parentheses, the title is the syllable line from the file name.

### Recording

The bundled settings turn on both "Play & Listen" and automatic stop. That step-by-step mode is described first. The other two are chosen in Settings. The lesson screen itself has no mode switch.

Before recording, if "Play a beep to start recording" is on, a short tone plays. The bundled tone is 860 Hz for 80 ms. After the take, if "Play the ready beep signal" is on, two tones play in sequence: the bundled pair is 480 Hz and then 260 Hz.

While recording, level bars run in the center. The scale is logarithmic so a quiet sound still shows. The bars are green while recording, and they use the theme accent while audio is playing back.

**Play & Listen, the bundled mode.** The center is a round button captioned "Press to start". Pressing it plays the reference ("Playing...", "Listen carefully"). Then a short wait, "Get ready...": 50 ms in the bundled settings, the field "Post-Playback Delay (ms)". After the beep the microphone opens ("Listening..."). Recording ends on its own once silence follows the voice. The bundled silence is 500 ms, the field "Silence Duration (ms)". Then "Processing..." and the scores.

If the voice is never confirmed before the wait runs out, the button becomes a retry and the caption is "No speech detected — press to try again". That wait is not scored. The word "speech" on the button means the detector did not confirm the start of the phrase. The bundled wait is 5000 ms, the field "Listen Window Timeout (ms)". Onset is confirmed after about 40 ms of consecutive positive detector decisions. A take that is too short is dropped, and the listen window opens again.

"Play Reference" on the left is hidden in this mode: the center button plays the reference. "Listen to Yours" on the right becomes available after a take.

**Automatic mode.** Turn off "Enable \"Guided\" training mode" and leave "Auto Stop Recording" on. Recording starts by itself, with no separate start button. "Play Reference" is on the left: playback pauses the loop. "Pause" and "Continue" sit below. "Continue" resumes recording without a new calibration. Loop captions are "Listening...", "Processing...", and "Paused".

**Manual mode.** Turn off "Auto Stop Recording". "Play & Listen" turns off with it: that mode runs only together with auto-stop. Auto-stop with Play & Listen left off is the separate automatic mode. The center button reads "Record", and "Recording" while a take is open. A second press stops the take. "Play Reference" and "Listen to Yours" stay on the sides.

[Screenshot: a lesson in Play & Listen, the similarity and tonal-error card, both curves, and the playback buttons]

A microphone take whose alignment cost is at least the configured limit is dropped and is not written to statistics. The bundled limit is 0, so the limit is off and microphone takes are kept. A file opened with "Open" is scored even when the limit is greater than zero.

An automatic stop that is too short is not saved either. The bundled minimum length is 30% of the reference length, the field "Minimum Record Length (%)".

### Playback and the detailed view

- "Play Reference", or the center button in Play & Listen, plays the lesson.
- "Listen to Yours" plays the last take from this visit to the screen.
- "Advanced" opens the detailed view: reference and take waveforms, pitch, processed pitch, log pitch, UMP, amplitude and its derivative, spectrum, cepstrum, detector curves, dynamic-programming distances, and the best alignment cost. Which graphs appear depends on the "Show ..." switches in the advanced settings. That screen has "Show Settings" and "Hide Settings". The two percents stay on the lesson screen. The detailed view does not repeat them.

### Recordings

"My recordings" lists the WAV files in `data/records`. A row that has history shows the file name, the lesson path, the score word and the similarity percent, and play and delete buttons. A date is stored in the history and is not drawn on the card. The tonal error is not shown in this list. Tapping a row opens the detailed view of that recording against its lesson. "Delete All" asks for confirmation. An empty list says "No records found". Search matches the file name and the lesson name.

### Where the data stays

Recordings, scores, and settings stay on the device. "Delete user data" in Settings removes statistics and saved recordings, then builds statistics again from the current WAV files. A single recording is removed with the button on its card. The full description is the in-app "Privacy Policy".

## 3. Exercise library

Lessons live in `data/patterns`. The app shows folder names as stored and opens WAV files only. All 50 bundled files are mono, 8000 Hz, 16-bit. Every bundled WAV contains cue marks labeled `n`. Those are the nuclei of the phrase. The bundled set has no separate approach or release marks. Captions under the lesson graph come from the file name: parentheses are removed, the line is split on commas, and the pieces are placed under the nuclei.

A Sound Forge peak file with the extension `.sfk` may sit beside a lesson. The app does not open those files and does not list them as lessons. The `data/patterns` tree in this repository contains no `.sfk` files.

The three top folders, spelled as they are on disk:

1. `1 Useful  singing examples` (two spaces between Useful and singing)
2. `2 Singing exercises`
3. `3 Song examples`

[Screenshot: lessons inside a folder, with All lessons, New, Improve, and Mastered]

The number at the start of a file name distinguishes the recording. Where several files share a syllable line, they are different WAV files, not copies of one file.

### `1 Useful  singing examples`

17 files. Two branches: `Musical singing` and `Singing techniques`.

#### `Musical singing` / `Alt`

Six files. The name carries the manner and the syllable line.

| File | Manner in the name | Syllable line in the name |
| --- | --- | --- |
| `1 (Staccato)  Do, Re, Mi, Fa, Sol, Fa, Mi, Re, Do,.wav` | Staccato | Do, Re, Mi, Fa, Sol, Fa, Mi, Re, Do |
| `2 (Legato)  Do, Re, Mi, Fa, Sol, Fa, Mi, Re, Do,.wav` | Legato | the same line |
| `3 (Staccato)  Si, Re, Fa, Re, Si,.wav` | Staccato | Si, Re, Fa, Re, Si |
| `4 (Legato)  Si, Re, Fa, Re, Si,.wav` | Legato | the same line |
| `5 (Staccato)  Do, Mi, Re, Fa, Mi, Sol,.wav` | Staccato | Do, Mi, Re, Fa, Mi, Sol |
| `6 (Legato)  Do, Mi, Re, Fa, Mi, Sol,.wav` | Legato | the same line |

#### `Musical singing` / `Baritone`

Six files. Some names use Re-sh and Fa-sh in place of Re and Fa. Spaces and commas are kept as in the file.

| File | Manner in the name | Syllable line in the name |
| --- | --- | --- |
| `1  (Staccato)  Do, Re, Mi, Fa, Sol, Fa, Mi, Re, Do.wav` | Staccato | Do, Re, Mi, Fa, Sol, Fa, Mi, Re, Do |
| `2  (Legato)  Do, Re, Mi, Fa, Sol, Fa, Mi, Re, Do.wav` | Legato | the same line |
| `3   (Staccato)  Si, Re-sh, Fa-sh Re-sh, Si.wav` | Staccato | Si, Re-sh, Fa-sh Re-sh, Si |
| `4  (Legato)  Si, Re-sh, Fa-sh, Re-sh, Si.wav` | Legato | Si, Re-sh, Fa-sh, Re-sh, Si |
| `5  (Staccato)  Do, Mi, Re, Fa, Mi, Sol.wav` | Staccato | Do, Mi, Re, Fa, Mi, Sol |
| `6  (Legato)  Do, Mi, Re, Fa, Mi, Sol.wav` | Legato | the same line |

#### `Singing techniques`

Five files.

| File | Manner in the name | Syllables in the name |
| --- | --- | --- |
| `1  (Legato Arpeggio)  a,a,a,a,a,a,a,.wav` | Legato Arpeggio | a, repeated |
| `2  (Legato Crescendo)  a,a,a,a,a,a,a,a,.wav` | Legato Crescendo | a, repeated |
| `3  (Legato Decrescendo)  a,a,a,a,a,a,a,a,a,a,.wav` | Legato Decrescendo | a, repeated |
| `4  (Glissando Crescendo)  uo,uo,uo,uo,.wav` | Glissando Crescendo | uo, repeated |
| `5  (Glissando  Descending) y,y,y,y,y,y,y,.wav` | Glissando Descending | y, repeated |

### `2 Singing exercises`

30 files. Two folders: `1 Voice Warming` and `2 Humming Singing`.

#### `1 Voice Warming`

Five recordings. The syllable line in the name is the same for all of them: `m, m, m, m, ma, a, a, a`. Files: `1 m, m, m, m, ma, a, a, a,.wav` through `5 m, m, m, m, ma, a, a, a,.wav`.

#### `2 Humming Singing`

Five subfolders, each with five recordings that share one syllable line.

| Folder | Syllable line in files 1-5 |
| --- | --- |
| `1 (ma,ma, ...)` | `ma,ma,ma,ma,ma,ma,ma,ma,ma,ma` |
| `2 (na,na, ...)` | `na,na,na,na,na,na,na,na,a,na` |
| `3 (i, i, ...)` | `-i,-i,-i,-i,-i,-i,-i,-i,-i,-i` (file 2 has more spaces before `-i`) |
| `4 (m,m, ...)` | `m,m,m,m,m,m,m,m,m,m,m,m,m,m` |
| `5 (m...m+m...m)` | `m,m,m,m,m,m,m,m,m,m` |

### `3 Song examples`

Three fragments, one WAV each.

| Folder | File name, which is also the syllable line |
| --- | --- |
| `1 Happy berthday` | `Ha,ppy,berth,day,to,you,Ha,ppy,berth,day,to,you,Ha,ppy,berth,day,Ha,ppy,berth,day,Ha,ppy,berth,day,to,you,.wav` |
| `2 Ой мороз, мороз` | `Ой, мо,роз, мо,роз, Не, мо,розь, ме,ня, не, мо,розь, ме,ня, мо,его, ко,ня,.wav` |
| `3 Касіў Ясь канюшыну` | `Ка,сиу,Ясь,ка,ню,шы,ну,Ка,сиу,Ясь,ка,ню,шы,ну,Ка,сиу,Ясь,ка,ню,шы,ну,па,гля,дау,на,дзяу,чы,ну,.wav` |

The names are kept literally, including the spelling inside the files.

## 4. Results and metrics

[Screenshot: the Melodic Similarity and Tonal Error card above the two curves]

After a take, two columns sit at the top.

**Melodic Similarity.** Pearson correlation of the two aligned, normalized pitch curves, times 100. A negative correlation is shown as 0. A matching shape is 100. The number is rounded to a whole percent. Beside it, in parentheses, is the change from the previous saved attempt: ▲ when similarity rose, ▼ when it fell, ● when it did not change. Under the number are up to five earlier values, newest first.

**Tonal Error.** It uses those same aligned samples. The screen shows `M_p × 100`, also as a whole percent. For the error, a smaller number is better, so ▲ here means the error grew. If an older attempt was saved without an error, that slot stays empty, and a new attempt has a percent. "My recordings" stores similarity only. The error is written into the lesson statistics, beside the last five attempts, and appears again when you open that lesson.

The graph curves are the unified melodic profile: the normalized pitch contour after the take has been time-aligned to the reference. Gray bands mark nuclei labeled `n` in the WAV. The Y axis is hidden on this graph. The gap between the curves is filled with the color of your curve.

If "Use Only N" is on, both percents use only the nucleus samples. The lesson graph still draws the whole profile. The bundled switch is off, so the percents use the whole aligned curve. If you turn it on and the shared nuclei cannot be found, the comparison is invalid: the current percents are not shown and the take is not written to statistics. An empty or non-finite curve is handled the same way.

<!-- Draft: the M_p formula is still waiting for confirmation by the method author. -->

**Draft.** The exact tonal-error formula is still waiting for confirmation by the method author. What follows is the calculation the program runs now.

On each shared sample the app takes the absolute difference between the reference and your curve. Those absolute values are combined as a power mean:

`M_p = (mean of |reference - you| raised to p) raised to 1/p`

The default exponent is `p = 3`: the cube root of the mean of the cubes. One large miss weighs more than many small ones. Unequal lengths use the shared prefix. An empty input returns 0. The percent on screen is of the normalized contour, not of cents or hertz.

Change `p` with "Tonal Error Power" in the "Error calculation" section. In `settings.ini` the key is `tonalErrorPower` in the `[%General]` section. The section is spelled that way, with a percent sign: that is how Qt writes the General group. The value must be finite and greater than zero, otherwise the field is left unchanged. If the key is missing, the app uses 3.

## 5. Settings

[Screenshot: the Settings page with the Advanced switch and the General, Error calculation, and Automated Recording (VAD) sections]

The page title is "Settings". Changes are written to `settings.ini` immediately.

"Advanced" at the top only shows or hides the extra fields. It is not stored. After a restart the extra fields are hidden again.

The defaults below are the values in the bundled `settings.ini`. That is what a new install shows. If a key is removed from the file, the program substitutes a fallback from the code, and for several keys that fallback is different. The most visible fallbacks: "Use Only N" turns on (it is off in the bundle), "DTW Distance Limit" becomes 100 (the bundle uses 0, so the limit is off), "Energy Threshold (Pe)" becomes 10000 (the bundle uses 0.5), and "Minimum Record Length (%)" becomes 100 (the bundle uses 30). Leave the keys in place if you want the bundled behavior.

List values such as `max`, `RAPT`, `Median`, and `Viridis` stay in English in the Russian interface as well.

### Always visible

#### General

The on-screen section is "General". In the Russian interface the same section is labeled "Базовые". In the file it is the `[%General]` section.

| Setting | Key | Bundled value | Meaning |
| --- | --- | --- | --- |
| Language | `language` | `en` | Interface language: `en` or `ru`. |
| Theme | `theme` | `system` | Light, Dark, or System. |
| Primary Color | `primaryColor` | `stainless_steel` | Color of buttons, selection, and the home-screen ring. Choices: Blue, Green, Purple, Orange, Red, Stainless Steel. It does not recolor the pitch curves. |
| Show Navigation Menu | `showNavigationMenu` | on | Bottom bar or side rail. When off, sections open from the menu, and long pages keep a visible scrollbar. |
| Font Size | `fontSizeMultiplier` | `1.3`, shown as Normal | Small = 1.0, Normal = 1.3, Big = 1.6. |
| Delete user data | no key | an action | Asks for confirmation, then deletes statistics and recordings on this device. |

"Language Title" (`languageTitle`, bundled value `Singing Lessons`) is visible only while Advanced is on. It is the chip on the home screen, not the translation of the interface.

#### Error calculation

| Setting | Key | Bundled value | Meaning |
| --- | --- | --- | --- |
| Tonal Error Power | `[%General]/tonalErrorPower` | `3` | Exponent `p` of the power mean. A larger `p` gives a large miss still more weight. See section 4 and the Draft note. |

#### Automated Recording (VAD)

| Setting | Key | Bundled value | Meaning |
| --- | --- | --- | --- |
| Enable "Guided" training mode | `guidedModeEnabled` | on | Step-by-step lesson: reference, delay, listen window, recording. Turning it on also turns auto-stop on. |
| Auto Stop Recording | `autoStopRecording` | on | Recording ends after silence. Turning it off switches the lesson to the Record button and turns Play & Listen off. |
| Autocalibrate before recording | `autoCalibrate` | on | Listens to silence before entering the library. Available while auto-stop is on. |
| Play a beep to start recording | `playSignalBeforeRecording` | on | A short tone before the microphone opens. |
| Play the ready beep signal | `playSignalAfterRecording` | on | Two tones after the take. |

### Only while Advanced is on

Detector method, threshold, and calibration fields are enabled while auto-stop is on. The listen-window and delay fields are enabled while Play & Listen is on. The energy threshold and its Calibrate button are shown for Energy, Hybrid AND, and Hybrid OR. Autocorrelation fields are shown for Autocorrelation and both hybrids. The separate Calibrate button next to autocorrelation is shown only for the Autocorrelation method: in a hybrid method the second calibration follows the first in the same dialog.

The Calibrate button tooltip still says 2 seconds. The dialog itself names the time from "Calibration Duration (ms)". The bundled duration is 1000 ms.

| Setting | Key | Bundled value | Meaning |
| --- | --- | --- | --- |
| Language Title | `languageTitle` | `Singing Lessons` | The chip on the home screen. |
| Listen Window Timeout (ms) | `guidedListenTimeoutMs` | `5000` | How long Play & Listen waits for the phrase to start. |
| Post-Playback Delay (ms) | `guidedPrePlayListenDelayMs` | `50` | Pause after the reference and before the microphone. |
| VAD Method | `vadMethod` | `0`, Energy | 0 energy, 1 autocorrelation, 2 Hybrid AND (both must agree), 3 Hybrid OR (either one is enough). |
| Calibration Duration (ms) | `vadCalibrationDurationMs` | `1000` | How long to listen to silence. |
| Silence Duration (ms) | `autoStopSilenceDuration` | `500` | Silence after which auto-stop ends the recording. |
| Minimum Record Length (%) | `minimumRecordLengthPercent` | `0.3`, shown as 30 | Fraction of the reference length. A shorter auto-stopped take is not saved. The file stores a fraction from 0 to 1. The screen shows percent. |
| Energy Threshold (Pe) | `vadThreshold` | `0.5` | Threshold of the energy detector. Calibration overwrites it from the room silence. |
| Autocorr. Threshold | `autoCorrThreshold` | `0.1` | Threshold of the periodicity detector. Autocorrelation calibration overwrites it. |
| Autocorr. Threshold K: | `autoCorrThresholdK` | `1` | Multiplier for the autocorrelation threshold. |
| Autocorr Min F0 (Hz) | `autoCorrMinF0` | `50` | Lower edge of the band where the detector looks for a voice. |
| Autocorr Max F0 (Hz) | `autoCorrMaxF0` | `500` | Upper edge of that band. |
| Show A(n) | `showVadA` | on | Detector amplitude curve in the detailed view. |
| Show U(n) | `showVadU` | on | Smoothed detector curve in the detailed view. |
| Show V(n) | `showVadV` | on | Detector variation curve in the detailed view. |
| Show Corr. | `showVadCorr` | on | Autocorrelation curve in the detailed view. |
| Before freq (Hz) | `beepBeforeFreq` | `860` | Pitch of the tone before recording. |
| Before duration (ms) | `beepBeforeDuration` | `80` | Length of that tone. |
| Before amplitude | `beepBeforeAmplitude` | `0.6` | Loudness of that tone, from 0 to 1. |
| After freq 1 (Hz) | `beepAfterDoubleFreq1` | `480` | First tone after the recording. |
| After dur 1 (ms) | `beepAfterDoubleDur1` | `60` | Length of the first tone. |
| After freq 2 (Hz) | `beepAfterDoubleFreq2` | `260` | Second tone after the recording. |
| After dur 2 (ms) | `beepAfterDoubleDur2` | `120` | Length of the second tone. |
| After amplitude | `beepAfterDoubleAmplitude` | `0.5` | Loudness of the two tones after the recording. |

#### Pitch

The show-curve keys and "Use Only N" are stored in the `[Amplitude]` section, while the screen places them under Pitch. The other keys of this section are in `[Pitch]`.

| Setting | Key | Bundled value | Meaning |
| --- | --- | --- | --- |
| Show F0 | `showF0` | on | Raw fundamental-frequency contour in the detailed view. |
| Show Processed Pitch (F0) | `showProcessedPitch` | on | Contour after interpolation and smoothing. |
| Show Log Pitch (LOG_F0) | `showLogPitch` | off | Logarithmic contour in the detailed view. |
| Use Only N | `useOnlyN` | off | Compute similarity and tonal error on nuclei only. The lesson graph stays complete. |
| Algorithm | `algorithm` | `RAPT` | The only list entry. Fundamental-frequency extraction. |
| Frame Shift (ms) | `frameShift` | `64` | The label says milliseconds. The pitch extractor receives the number as a hop in samples, with no conversion from milliseconds. At 8000 Hz a hop of 64 samples is 8 ms of audio. |
| Sample Rate (Hz) | `sampleRate` | `8000` | Rate used for pitch. It matches the rate of the bundled WAV files. |
| Min F0 (Hz) | `minF0` | `70` | Lower fundamental-frequency limit. |
| Max F0 (Hz) | `maxF0` | `700` | Upper fundamental-frequency limit. |
| Voicing Threshold | `voicingThreshold` | `0` | Voicing threshold passed to the RAPT algorithm. |
| Pitch Normalization | `pitchNormalization` | `max` | `max` scales the peak to 1 and keeps each sample's ratio to that peak. `min_max` stretches the minimum and maximum across the full range. `mean` centers the contour on its mean, then maps it to the range 0 to 1. |
| Pitch Interpolation | `pitchInterpolationType` | `Monotone` | How gaps are filled: None, Linear, Cubic, Akima, Monotone. |
| Pitch Smoothing | `pitchSmoothing` | `Median` | None, MovingAverage, Median, Gaussian, or Spline. |
| Smoothing Window Size | `pitchSmoothingWindowSize` | `16` | Window for the moving methods. Hidden when Spline is selected. |
| Gaussian Sigma | `pitchGaussianSmoothingSigma` | `2` | Shown when Gaussian is selected. |
| Spline Penalty | `pitchSplineSmoothingPenalty` | `10` | Shown when Spline is selected. |

#### Pitch Log

Keys in the `[DP]` section.

| Setting | Key | Bundled value | Meaning |
| --- | --- | --- | --- |
| Smoothing Window Size | `pitchLogSmoothingWindowSize` | `64` | Median smoothing of logarithmic pitch. |
| Moving Average Size | `pitchLogSmoothingMovingAverageSize` | `64` | The following smooth of the same contour. |
| Transform to Binary | `transformPitchLogToBinary` | off | After smoothing, keep only 0 and 1. |
| Binary Threshold | `transformPitchLogThreshold` | `0.1` | The level above which a sample becomes 1. |

#### UMP

Keys in the `[UMP]` section. UMP on screen is the unified melodic profile.

| Setting | Key | Bundled value | Meaning |
| --- | --- | --- | --- |
| Show UMP | `showUMP` | on | The profile in the detailed view. The lesson screen draws the profile even when this switch is off. |
| Smoothing | `umpSmoothing` | `None` | None, MovingAverage, Median, Gaussian, Spline. |
| Smoothing Window Size | `umpSmoothingWindowSize` | `32` | Window for the moving methods. |
| Gaussian Sigma | `umpGaussianSmoothingSigma` | `1` | For Gaussian. |
| Spline Penalty | `umpSplineSmoothingPenalty` | `1` | For Spline. |

#### Amplitude

Keys in the `[Amplitude]` section.

| Setting | Key | Bundled value | Meaning |
| --- | --- | --- | --- |
| Show Amplitude | `showAmplitude` | off | Envelope in the detailed view. |
| Show Amplitude Derivative | `showAmplitudeDerivative` | off | Envelope derivative in the detailed view. |
| Window | `window` | `256` | Envelope window length. |
| Shift | `shift` | `128` | Envelope window hop. |
| Smoothing | `amplitudeSmoothing` | `Gaussian` | None, MovingAverage, Median, Gaussian. This list has no Spline entry. |
| Smoothing Window Size | `amplitudeSmoothingWindowSize` | `32` | Envelope smoothing window. |
| Gaussian Sigma | `amplitudeGaussianSmoothingSigma` | `2` | For Gaussian. |

#### Spectrum

Keys in the `[Spectrum]` section.

| Setting | Key | Bundled value | Meaning |
| --- | --- | --- | --- |
| Show Spectrum | `showSpectrum` | off | Spectrogram in the detailed view. |
| Show Cepstrum | `showCepstrum` | off | Cepstrogram in the detailed view. |
| FFT Length | `specFftLength` | `1024` | 1024, 2048, 4096, or 8192. If there is no spectrum, the detailed view suggests increasing the FFT length. |
| F0 Refinement | `specF0Refinement` | on | Refine the spectrum with the fundamental frequency. |
| Use Log Scale | `specUseLogScale` | on | Logarithmic spectrum scale. |
| Color Scheme | `specColorScheme` | `Viridis` | Viridis, Plasma, Hot, or Cool. This is the spectrogram palette, not the color of the lesson curves. |
| Cepstrum Order | `cepstrNumOrder` | `15` | Cepstrum order. |

#### DP Calculation

Keys in the `[DP]` section. These streams time-align your recording to the reference before similarity and error are computed. An enabled stream has a "Coeff." weight.

| Setting | Key | Bundled value | Meaning |
| --- | --- | --- | --- |
| Show DTW Distances | `showDtwAlignment` | on | Alignment graph in the detailed view. |
| Fixed start/end | `dpUseFixedStartEndDP` | on | Alignment start and end are pinned to the file boundaries. |
| Use Pitch Log as Mask | `dpUsePitchLogAsMask` | off | Extra mask from logarithmic pitch. |
| DTW Distance Limit | `dtwDistanceLimit` | `0` | A microphone take with this cost or higher is dropped. 0 turns the limit off. |
| Use Pitch | `dpUsePitch`, `dpPitchCoef` | on, weight `1` | Fundamental-frequency stream. |
| Use Pitch Derivative | `dpUsePitchDerivative`, `dpPitchDerivativeCoef` | on, weight `1` | Pitch-derivative stream. |
| Use Pitch Log | `dpUsePitchLog`, `dpPitchLogCoef` | off, weight `1` | Logarithmic-pitch stream. |
| Use Amplitude | `dpUseAmplitude`, `dpAmplitudeCoef` | off, weight `1` | Amplitude stream. |
| Use Amp Derivative | `dpUseAmplitudeDerivative`, `dpAmplitudeDerivativeCoef` | off, weight `1` | Amplitude-derivative stream. |
| Use Spectrum | `dpUseSpectrum`, `dpSpectrumCoef` | off, weight `1` | Spectrum stream. |
| Use Cepstrum | `dpUseCepstrum`, `dpCepstrumCoef` | on, weight `5` | Cepstrum stream. In the bundle its weight is higher than the others. |
| Match Coefficient | `dpMatchCoef` | `1` | Cost of a match step. |
| Insertion Coefficient | `dpInsertionCoef` | `1` | Cost of an insertion. |
| Deletion Coefficient | `dpDeletionCoef` | `1` | Cost of a deletion. |

For ordinary practice, leave the advanced pitch, spectrum, and alignment sections as bundled. Change them when a recording is being cut off, a curve is empty, or the detailed view is missing a graph you need.

## 6. Themes

The theme is chosen in Settings: Light, Dark, or System. The bundled value is System.

The "Dark Mode" switch in the drawer, and the sun or moon button on a wide window, write Light or Dark directly. They do not put the setting back to System. The button tooltip is "Light theme" or "Dark theme".

[Screenshot: the same lesson in the light and dark themes, with the same curve colors on a light plot panel]

Curve colors are the same in both themes:

- reference: `#4B2A83`
- your take: `#D55E00`
- both lines have the same width
- the gap between them is filled with `#D55E00` at opacity 0.2
- nucleus bands: `#7A8294`
- plot panel: `#F9F9FF` in the light theme and `#E9ECF4` in the dark theme

In the dark theme the plot panel is lighter than the rest of the background, so the lines stay as readable as in the light theme. The theme accent colors the buttons and the repertoire ring. It does not recolor these lines.

## 7. Practice tips and troubleshooting

- Sing the reference through once before you read the percents. In the bundled mode, listen first, then come in after the short tone.
- Keep the microphone at the same distance from take to take. The center bars show whether the app hears you. If they barely move, come closer or raise the system input level. If they sit at the top while the room is quiet, lower the gain: room noise will get into the recording.
- Stay quiet during calibration. After you change room or microphone, enter the library again, or press Calibrate in the advanced settings.
- A noisy room is easier to mistake for the start of a phrase when the energy threshold is low. After calibration the threshold follows the current silence.
- No curve for your take. The recording may have been under the threshold, shorter than the minimum length, cut off before onset was confirmed, or dropped by a DTW distance limit you set above zero. The percent then stays unchanged and is not written to statistics.
- The caption "No speech detected" in Play & Listen means the phrase start was not confirmed during the listen window. Press the button again. If it keeps happening, check the microphone, the calibration, and that you start singing soon after the beep.
- The lesson list is empty. `data/patterns` with the WAV files was not copied next to the program. `.sfk` files alone are not lessons.
- An old attempt has no error percent. Statistics saved before this field existed keep similarity only. Sing the lesson once more: the new attempt gets both numbers.
- The error percent looks large while the curves are close, or small while the miss is obvious. The curves are normalized, and the formula is still a draft. Read the lines and both numbers together.
- The detailed view is empty. Turn Advanced on and enable the "Show ..." switch you need. For an empty spectrum the app suggests increasing the FFT length.

## 8. Planned features

These metrics are not in the app. The lesson screen currently shows similarity (Pearson correlation) and the tonal error from section 4. The list below is from `TODO.md` and should be read as a plan.

**Pitch**

- Raw Pitch Accuracy: the share of voiced frames within a tolerance of the reference. The intended tolerance is 50 cents.
- Raw Chroma Accuracy: the same comparison, without counting octave errors.
- Voicing Recall and Voicing False Alarm: the share of voiced frames that were found, and the share of silence mistaken for sound.
- Overall Accuracy: one percent for the whole take, pitch together with the voiced-or-silent decision.
- Pitch deviation in cents: mean absolute error and root-mean-square error between the reference frequency and the sung frequency. That needs absolute pitch in cents. The normalized curves used today for similarity and `M_p` are not enough.

**Rhythm**

- Onset F-measure: note onsets within ±50 ms, precision and recall together.
- Note-level F-measure with offsets: both the onset and the offset must match. The tolerance is 20% of the note length or 50 ms.
- Deviation of inter-onset intervals from the reference, so a speed-up or a slow-down shows up.
- An overall rhythmic score from the alignment that is already computed. Alignment for similarity is already there. A separate rhythm score is not.

**Loudness**

- RMS envelope correlation between the reference and the take.
- Short-term LUFS.
- Dynamic range and crest factor, peak against RMS.
- Envelope correlation for crescendo, diminuendo, and accents.

Adjustable thresholds in cents and milliseconds, and noise filtering or loudness normalization before scoring, are not done either.
