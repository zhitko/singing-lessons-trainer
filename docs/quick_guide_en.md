# Singing Lessons Trainer

The vocal exercises are presented as audio files recorded by experienced vocal teachers. The proposed set of exercises relies to a large extent on the speech-level singing method developed by the well-known vocal teacher Seth Riggs. Training is based on lip and tongue trills, balancing vowel and consonant sounds, and sliding "sirens".

Singing Lessons Trainer plays a reference sung by a vocal teacher. You sing the same line. The app draws both pitch curves and scores melodic similarity and a tonal error. The bundle has vocal exercises, examples of musical singing, and three short song fragments. Recordings stay on the device.

## Lessons

Three top folders in `data/patterns`, with the names stored on disk:

- `1 Useful singing examples`
- `2 Singing exercises`
- `3 Song examples`

![Lesson library](images/en/02-library.png)

The three folders on the Lesson library screen.

![Lesson list](images/en/03-lessons.png)

Lessons in the first folder. "Musical singing/Alt" is expanded.

Each lesson is a WAV file, mono, 8000 Hz. The file contains nucleus marks labeled `n`. The app opens WAV files only.

## How to practice

![Home](images/en/01-home.png)

1. On the "Practice studio" home screen, press "Start singing". If autocalibration is on, stay quiet while the room noise is measured.
2. Open a folder and choose a WAV lesson. Filters: "All lessons", "New", "Improve" (best similarity under 90%), and "Mastered" (90% or higher).
3. The bundled mode is Play & Listen. Press the round "Press to start" button, listen to the reference, and sing the same line after the short beep. Recording stops when you go quiet.
4. "Listen to Yours" plays the last take. Automatic mode (recording starts on its own, with Pause and Play Reference) and the manual Record button are chosen in Settings.
5. Compare the curves. The reference is drawn in dark purple, and your take in orange. Those colors are the same in the light and dark themes. The plot panel stays light in both.

![Lesson before a take](images/en/04-lesson.png)

The lesson before a take: the reference is on the graph, and the center button reads "Press to start".

## Scores

**Melodic Similarity** is how closely the shape of your melody matches the reference, as a percent. If the melody moves the opposite way, the screen shows 0. The arrow compares the take with the previous saved similarity.

**Tonal Error** sits beside it, also as a percent. It adds up the misses along the phrase: one large miss weighs more than many small ones. A smaller number is better. The default power is 3, and you change it with "Tonal Error Power" in Settings.

![Take result](images/en/05-lesson-result.png)

After a take, both numbers sit at the top and both curves are on the graph.

## What stays on the device

The app needs the microphone. Recordings, scores, and settings stay on the device. A recording is deleted in "My recordings". "Delete user data" in Settings removes statistics and saved recordings. Details are in the in-app privacy notice.

![My recordings](images/en/06-recordings.png)

![Settings](images/en/07-settings.png)
