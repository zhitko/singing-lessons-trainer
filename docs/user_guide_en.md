# User Guide. Singing Lessons Trainer

Application version 0.1.0.

## Contents

1. [Preface](#1-preface)
2. [Getting started](#2-getting-started)
3. [Exercise library](#3-exercise-library)
4. [Results and metrics](#4-results-and-metrics)
5. [Settings](#5-settings)
6. [Themes](#6-themes)
7. [Practice tips and troubleshooting](#7-practice-tips-and-troubleshooting)

## 1. Preface

Singing Lessons Trainer is for vocal practice. You listen to a reference sung by a teacher, sing the same line, and see both pitch curves. The app scores melodic similarity and a tonal error.

The vocal exercises are presented as audio files recorded by experienced vocal teachers. The proposed set of exercises relies to a large extent on the speech-level singing method developed by the well-known vocal teacher Seth Riggs. Training is based on lip and tongue trills, balancing vowel and consonant sounds, and sliding "sirens".

The bundled set has vocal exercises, examples of musical singing, and three short song fragments. Folder and file names are kept as they were recorded, including spaces and spelling.

## 2. Getting started

### Install

The app needs a microphone and audio output. On Android it requires Android 8 or newer and the package `by.intoncore.singinglessonstrainer`. The first launch asks for microphone permission.

How to run a build you already have:

- Windows. Unzip the archive into a folder you can write to, then run `SingingLessonsTrainer.exe`. Settings, statistics, and recordings stay in that folder: `settings.ini`, `statistics.json`, `data/patterns`, `data/records`.
- Linux, AppImage. Mark the file executable and run it. If the folder that holds the image is writable, data is copied to `by.intoncore/SingingLessonsTrainer` next to the image. If that folder is read-only, the app uses the Qt system data directory.
- Linux, a local build. Data is stored in `by.intoncore/SingingLessonsTrainer` next to the executable.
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
  - "Lessons explored" is how many lessons you have sung, and how many lessons are in the library.
- The "Build your repertoire" card. The ring is the share of lessons you have opened and sung at least once. It is the share of lessons tried, and the average similarity is the other figure. "Open library" goes to the same place as "Start singing".

![Home](images/en/01-home.png)

The home screen before the first lesson. "Start singing" opens the library. "Your practice" is at zero, and the repertoire ring is empty.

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

The screen title is "Lesson library". The headings are "What will you sing today?" and "Choose a vocal exercise or a song to begin." Folder search uses the placeholder "Search categories". On a wide window, folders and lessons sit side by side.

A folder opens the WAV list. The list title is the folder name as stored on disk. Under it are the lesson count, the "Search lessons" field, and the filters:

- "All lessons"
- "New": no best similarity yet
- "Improve": best similarity under 90%
- "Mastered": best similarity of 90% or higher

Subfolders collapse and expand. A subfolder row shows how many of its lessons already have a result. A file row shows a status from the best similarity: "Not practiced yet", "Failure" (above 0 and below 20), "Bad" (from 20), "Medium" (from 40), "Good" (from 70), "Excellent" (from 90). Tapping a file opens the lesson.

![Lesson library](images/en/02-library.png)

The three bundled folders on the Lesson library screen.

![Lesson list](images/en/03-lessons.png)

Lessons in "1 Useful singing examples". "Musical singing/Alt" is expanded, and each row shows "Not practiced yet".

The lesson title is the text inside the first parentheses of the file name, when parentheses are present. That is how "Staccato" and "Legato Arpeggio" become the title. Without parentheses, the title is the syllable line from the file name.

### Recording

The bundled settings turn on both "Play & Listen" and automatic stop. That step-by-step mode is described first. The other two are chosen in Settings. The lesson screen itself has no mode switch.

Before recording, if "Play a beep to start recording" is on, a short tone plays. The bundled tone is 860 Hz for 80 ms. After the take, if "Play the ready beep signal" is on, two tones play in sequence: the bundled pair is 480 Hz and then 260 Hz.

While recording, level bars run in the center. The scale is logarithmic so a quiet sound still shows. The bars are green while recording, and they use the theme accent while audio is playing back.

**Play & Listen, the bundled mode.** The center is a round button captioned "Press to start". Pressing it plays the reference ("Playing...", "Listen carefully"). Then a short wait, "Get ready...": 50 ms in the bundled settings, the field "Post-Playback Delay (ms)". After the beep the microphone opens ("Listening..."). Recording ends on its own once silence follows the voice. The bundled silence is 500 ms, the field "Silence Duration (ms)". Then "Processing..." and the scores.

![Lesson before a take](images/en/04-lesson.png)

The "1 Staccato" lesson before a take. The reference curve is already drawn, and the center button reads "Press to start".

If the voice is never confirmed before the wait runs out, the button becomes a retry and the caption is "No speech detected — press to try again". That wait is not scored. The word "speech" on the button means the detector did not confirm the start of the phrase. The bundled wait is 5000 ms, the field "Listen Window Timeout (ms)". Onset is confirmed after about 40 ms of consecutive positive detector decisions. A take that is too short is dropped, and the listen window opens again.

"Play Reference" on the left is hidden in this mode: the center button plays the reference. "Listen to Yours" on the right becomes available after a take.

**Automatic mode.** Turn off "Enable \"Guided\" training mode" and leave "Auto Stop Recording" on. Recording starts by itself, with no separate start button. "Play Reference" is on the left: playback pauses the loop. "Pause" and "Continue" sit below. "Continue" resumes recording without a new calibration. Loop captions are "Listening...", "Processing...", and "Paused".

**Manual mode.** Turn off "Auto Stop Recording". "Play & Listen" turns off with it: that mode runs only together with auto-stop. Auto-stop with Play & Listen left off is the separate automatic mode. The center button reads "Record", and "Recording" while a take is open. A second press stops the take. "Play Reference" and "Listen to Yours" stay on the sides.

A microphone take whose alignment cost is at least the configured limit is dropped and is not written to statistics. The bundled limit is 0, so the limit is off and microphone takes are kept. A file opened with "Open" is scored even when the limit is greater than zero.

An automatic stop that is too short is not saved either. The bundled minimum length is 30% of the reference length, the field "Minimum Record Length (%)".

### Playback and the detailed view

- "Play Reference", or the center button in Play & Listen, plays the lesson.
- "Listen to Yours" plays the last take from this visit to the screen.
- "Advanced" opens the detailed view: reference and take waveforms, pitch, processed pitch, log pitch, UMP, amplitude and its derivative, spectrum, cepstrum, detector curves, dynamic-programming distances, and the best alignment cost. Which graphs appear depends on the "Show ..." switches in the advanced settings. That screen has "Show Settings" and "Hide Settings". The two percents stay on the lesson screen. The detailed view does not repeat them.

### Recordings

"My recordings" lists the WAV files in `data/records`. A row that has history shows the file name, the lesson path, the score word and the similarity percent, and play and delete buttons. A date is stored in the history and is not drawn on the card. The tonal error is not shown in this list. Tapping a row opens the detailed view of that recording against its lesson. "Delete All" asks for confirmation. An empty list says "No records found". Search matches the file name and the lesson name.

![My recordings](images/en/06-recordings.png)

A saved take: file name, lesson, score word, and similarity percent.

### Where the data stays

Recordings, scores, and settings stay on the device. "Delete user data" in Settings removes statistics and saved recordings, then builds statistics again from the current WAV files. A single recording is removed with the button on its card. The full description is the in-app "Privacy Policy".

## 3. Exercise library

Lessons live in `data/patterns`. The app shows folder names as stored and opens WAV files only. The bundled files are mono, 8000 Hz, 16-bit. Every bundled WAV contains cue marks labeled `n`. Those are the nuclei of the phrase. The bundled set has no separate approach or release marks. Captions under the lesson graph come from the file name: parentheses are removed, the line is split on commas, and the pieces are placed under the nuclei.

A Sound Forge peak file with the extension `.sfk` may sit beside a lesson. The app does not open those files and does not list them as lessons.

The three top folders, spelled as they are on disk:

1. `1 Useful singing examples`
2. `2 Singing exercises`
3. `3 Song examples`

The first folder has two branches: `Musical singing` (`Alt` and `Baritone`) and `Singing techniques`. The second has `1 Voice Warming` and `2 Humming Singing`. The third holds three short song fragments, each in its own folder.

## 4. Results and metrics

After a take, two columns sit at the top.

**Melodic Similarity.** How closely the shape of your melody matches the reference, as a percent. A matching shape is 100. If the melody moves the opposite way, the screen shows 0. The number is rounded to a whole percent. Beside it, in parentheses, is the change from the previous saved attempt: ▲ when similarity rose, ▼ when it fell, ● when it did not change. Under the number are up to five earlier values, newest first.

**Tonal Error.** How far your curve strays from the reference, also as a whole percent. A smaller number is better, so ▲ here means the error grew. "My recordings" stores similarity only. The error is written into the lesson statistics, beside the last five attempts, and appears again when you open that lesson.

The graph curves are the unified melodic profile: the normalized pitch contour after the take has been time-aligned to the reference. Gray bands mark nuclei labeled `n` in the WAV. The Y axis is hidden on this graph. The gap between the curves is filled with the color of your curve.

![Take result](images/en/05-lesson-result.png)

After a take, melodic similarity and tonal error sit at the top. The reference is dark purple, and your curve is orange.

If "Use Only N" is on, both percents use only the nucleus samples. The lesson graph still draws the whole profile. The bundled switch is off, so the percents use the whole aligned curve. If you turn it on and the shared nuclei cannot be found, the comparison is invalid: the current percents are not shown and the take is not written to statistics. An empty or non-finite curve is handled the same way.

The error adds up the misses along the phrase. One large miss weighs more than many small ones. The default power is 3. The percent is about the shape of the curve, not the pitch in hertz. Change the power with "Tonal Error Power" in the "Error calculation" section. Zero and an empty value are left unused, and the previous number stays. If the setting is missing, the app uses 3.

## 5. Settings

The page title is "Settings". Changes are written to `settings.ini` immediately.

"Advanced" at the top only shows or hides the extra fields. It is not stored. After a restart the extra fields are hidden again.

The defaults below are the values in the bundled `settings.ini`. That is what a new install shows. If a key is removed from the file, the program substitutes a fallback from the code, and for several keys that fallback is different. The most visible fallbacks: "Use Only N" turns on (it is off in the bundle), "DTW Distance Limit" becomes 100 (the bundle uses 0, so the limit is off), "Energy Threshold (Pe)" becomes 10000 (the bundle uses 0.5), and "Minimum Record Length (%)" becomes 100 (the bundle uses 30). Leave the keys in place if you want the bundled behavior.

![Settings](images/en/07-settings.png)

The Settings page: language, theme, primary color, the navigation switch, and tonal error power.

List values such as `max`, `RAPT`, `Median`, and `Viridis` stay in English in the Russian interface as well.

### Always visible

#### General

The on-screen section is "General". In the Russian interface the same section is labeled "Базовые". In the file it is the `[%General]` section.

| Setting | Default value | Meaning |
| --- | --- | --- |
| Language | `en` | Interface language: `en` or `ru`. |
| Theme | `system` | Light, Dark, or System. |
| Primary Color | `stainless_steel` | Color of buttons, selection, and the home-screen ring. Choices: Blue, Green, Purple, Orange, Red, Stainless Steel. It does not recolor the pitch curves. |
| Show Navigation Menu | on | Bottom bar or side rail. When off, sections open from the menu, and long pages keep a visible scrollbar. |
| Font Size | `1.3`, shown as Normal | Small = 1.0, Normal = 1.3, Big = 1.6. |
| Delete user data | an action | Asks for confirmation, then deletes statistics and recordings on this device. |

"Language Title" (`languageTitle`, bundled value `Singing Lessons`) is visible only while Advanced is on. It is the chip on the home screen, not the translation of the interface.

#### Error calculation

| Setting | Default value | Meaning |
| --- | --- | --- |
| Tonal Error Power | `3` | How strongly one large miss outweighs small ones. A larger number gives a large miss still more weight. See section 4. |

#### Automated Recording (VAD)

| Setting | Default value | Meaning |
| --- | --- | --- |
| Enable "Guided" training mode | on | Step-by-step lesson: reference, delay, listen window, recording. Turning it on also turns auto-stop on. |
| Auto Stop Recording | on | Recording ends after silence. Turning it off switches the lesson to the Record button and turns Play & Listen off. |
| Autocalibrate before recording | on | Listens to silence before entering the library. Available while auto-stop is on. |
| Play a beep to start recording | on | A short tone before the microphone opens. |
| Play the ready beep signal | on | Two tones after the take. |

## 6. Themes

The theme is chosen in Settings: Light, Dark, or System. The bundled value is System.

The "Dark Mode" switch in the drawer, and the sun or moon button on a wide window, write Light or Dark directly. They do not put the setting back to System. The button tooltip is "Light theme" or "Dark theme".

Curve colors are the same in both themes:

- reference: dark purple
- your take: orange
- both lines have the same width
- the gap between them is filled with a pale orange
- nucleus bands: gray
- plot panel: nearly white in the light theme and light gray in the dark theme

In the dark theme the plot panel is lighter than the rest of the background, so the lines stay as readable as in the light theme. The theme accent colors the buttons and the repertoire ring. It does not recolor these lines.

## 7. Practice tips and troubleshooting

- Sing the reference through once before you read the percents. In the bundled mode, listen first, then come in after the short tone.
- Keep the microphone at the same distance from take to take. The center bars show whether the app hears you. If they barely move, come closer or raise the system input level. If they sit at the top while the room is quiet, lower the gain: room noise will get into the recording.
- Stay quiet during calibration. After you change room or microphone, enter the library again, or press Calibrate in the advanced settings.
- A noisy room is easier to mistake for the start of a phrase when the energy threshold is low. After calibration the threshold follows the current silence.
- No curve for your take. The recording may have been under the threshold, shorter than the minimum length, cut off before onset was confirmed, or dropped by a DTW distance limit you set above zero. The percent then stays unchanged and is not written to statistics.
- The caption "No speech detected" in Play & Listen means the phrase start was not confirmed during the listen window. Press the button again. If it keeps happening, check the microphone, the calibration, and that you start singing soon after the beep.
- The lesson list is empty. `data/patterns` with the WAV files was not copied next to the program. `.sfk` files alone are not lessons.
- The error percent looks large while the curves are close, or small while the miss is obvious. The curves are normalized. Read the lines and both numbers together.
- The detailed view is empty. Turn Advanced on and enable the "Show ..." switch you need. For an empty spectrum the app suggests increasing the FFT length.
