# Singing Lessons Trainer

**Singing Lessons Trainer** version 0.1.0 is a desktop and Android application for singing practice. Authors: Vladimir Zhitko and Boris Lobanov. The bundled lessons are vocal exercises and short song fragments recorded by vocal teachers. You listen, sing the same line, and the app draws both pitch curves. It scores melodic similarity and a mean tonal error.

The audio engine was taken from Inton Trainer 2 and renamed so this app can be installed beside it. The lesson set, the default settings, and the texts in this repository are for singing, not for that other product.

Install identity (distinct from Inton Trainer 2):

- Display name: Singing Lessons Trainer
- Android package: `by.intoncore.singinglessonstrainer` (`versionCode` 1)
- CMake project / target: `singing-lessons-trainer` / `appsinging-lessons-trainer`
- Settings organization / application: `by.intoncore` / `SingingLessonsTrainer`
- Writable data: beside `SingingLessonsTrainer.exe` on Windows (`settings.ini`, `data/patterns`, `data/records`); `<executable directory>/by.intoncore/SingingLessonsTrainer` on Linux and macOS (AppImage: that directory beside the image); Android: this package's AppDataLocation

No prebuilt packages are published yet.

---

## What It Does

### Core Concept

The application works on a **template-based training** model:

1. A **reference WAV file** is a vocal exercise or a short song fragment sung by a vocal teacher. The bundled set is in `data/patterns` (Singing exercises, Some songs examples, Examples of singing). Some WAV files have a sibling `.sfk` Sound Forge peak file; the app does not read `.sfk` and trains on the WAV, including any cue labels stored in the WAV.
2. You **sing** the same line.
3. The app **aligns** your recording to the reference using constrained DTW across multiple configurable acoustic streams (pitch, pitch derivative, log pitch, amplitude, amplitude derivative, spectrum, cepstrum).
4. It computes a **Unified Melodic Profile (UMP)** — a normalized pitch contour — for both recordings.
5. You get **melodic similarity** (Pearson correlation, 0–100%) and a **mean tonal error**. The error is the power mean of the absolute per-sample difference on those same aligned curves, exponent `p` (default 3, **Tonal Error Power** in the Settings page **Error calculation** section, `tonalErrorPower` in `settings.ini`). The screen shows that mean times 100, immediately after similarity. Boris Lobanov's exact formula picture was lost and this reading still needs his confirmation.

---

## User Experience Flow

### 1. Home Screen

The home screen greets you with:
- **Practice studio** with a musical staff and a microphone-led **"Start singing"** button (also accessible by keyboard).
- **Live statistics**: average melodic similarity, lessons mastered, and lessons explored vs. total.
- **Repertoire progress** showing your overall completion across the lesson library.

### 2. Selecting a Template

Tapping **Start singing** navigates to the **Lesson library**:

- Templates are organized in **folders** (categories and subcategories).
- Each folder can be drilled into; leaf folders show the individual WAV files.
- Files are displayed in an **accordion list** — subcategories collapse and expand with animated chevrons.
- Filter chips let you quickly show: **All**, **New** (not yet trained), **Improve** (score < 90%), or **Mastered** (score ≥ 90%).
- A **search bar** instantly narrows the list; active search auto-expands all accordion sections so results are never hidden.
- Each file item shows its **best score** so you can see progress at a glance.

### 3. Training

Selecting a template opens the **Training Page**:

**Automatic recording mode (VAD)**
- Recording starts immediately and automatically. You sing the line, then go silent — the app detects the end of the phrase via Voice Activity Detection (VAD) and stops the recording on its own.
- While you sing, a live **waveform visualizer** (symmetric bar graph around a pulsing dot) shows your microphone input in real time. Bars use a logarithmic scale to make quiet sounds visible and peaks expressive.
- After each utterance the app processes your recording and immediately shows the result, then restarts listening for the next attempt — a seamless, hands-free loop.
- A **Pause / Continue** button lets you temporarily suspend the recording loop (e.g. to listen to the reference or check graphs) without leaving the page.

**Guided ("Play & Listen") mode**
- An alternative to Auto mode, enabled in Settings. The training flow becomes a step-by-step cycle: press play → hear the reference → a short delay → the app opens a timed "listen window" → speak the phrase → the recording is automatically stopped and processed.
- A large play button (with redo icon on timeout) replaces the continuous VAD loop controls.
- If no singing is detected within the configurable **Listen Window Timeout**, the app returns to idle and lets you try again.
- The **Post-Playback Delay** setting controls the pause between the end of reference playback and microphone activation.
- You can switch between Auto and Guided at any time; pending recordings are cancelled cleanly.

**Manual recording mode**
- When auto-stop is disabled, a **Record button** appears. Tap once to start, tap again to stop. Useful for controlled environments or when VAD mis-fires.

**Result display**
- A **score card** at the top shows similarity and, after a take, the tonal-error percent immediately to its right. The similarity number bounces when it updates.
- A **trend indicator** (▲/▼/●) shows delta versus your immediately previous attempt.
- Up to **5 recent historical scores** are shown fading out to the right — closest result largest, oldest smallest — giving you an at-a-glance improvement curve.
- The **pitch graph** plots the reference contour as a wide, translucent blue line (`#0072B2`) and your aligned contour as a thin vermillion line (`#D55E00`), from the color-blind-safe Okabe-Ito palette. Those colors, the gray nucleus bands, and the light plot background are the same in the Light and Dark themes. The Dark theme keeps a light chart panel so the curves stay readable.

**Playback controls**
- **Play Reference** — listen to the reference recording while pausing the recording loop.
- **Listen to Yours** — listen to your last captured attempt.

**Advanced analysis**
- A button opens the full **Analysis Page** (TemplatePage) for a deep dive:
  - Side-by-side waveforms for reference and user.
  - Raw F0, processed pitch, log pitch, UMP graphs for both sides.
  - Amplitude and amplitude derivative envelopes.
  - Spectrogram and cepstrogram heat maps (color scheme selectable: Viridis, Plasma, Hot, Cool).
  - DTW alignment path visualization and per-stream distance curves.
  - VAD diagnostic curves (A(n), U(n), V(n), autocorrelation series) — togglable via Settings.

Each result is **automatically saved** to statistics. The home screen and file list update their scores the next time you visit.

### 4. Records

The **Records page** lists every WAV file saved from microphone sessions:

- Each entry shows the **file name**, the **reference it was trained against**, the **similarity score**, and the **recording date**.
- Tapping a record opens the **Analysis Page** with that recording pre-loaded against its reference, so you can review any past attempt in full detail.
- **Search bar** filters by file name or pattern name.
- **Delete All** button (with confirmation) clears the entire history; individual swipe-to-delete is available per item.

### 5. Reference Samples Browser

A separate **Categories / Reference Samples** section (accessible from the navigation menu) lets you browse the template library independently of training — useful for previewing files and checking scores without immediately launching the training loop.

### 6. Settings

A comprehensive settings panel organized with an **Advanced** toggle (non-persistent, at the top of the page). When Advanced is off, only the primary controls are shown:

| Section | What you control |
|---------|-----------------|
| **General (always visible)** | UI language (EN/RU), light/dark/system theme, accent color (Blue/Green/Purple/Orange/Red/Stainless Steel), navigation menu visibility, font size, delete user data |
| **Automated Recording (always visible)** | Enable Guided Mode, Auto Stop Recording, Auto-calibrate before recording, Calibrate button |
| **Advanced (hidden behind toggle)** | Language Title, Guided Mode subs (listen window timeout, post-playback delay), VAD Method, Calibration Duration, Silence Duration, Min Record Length %, Energy Threshold, Autocorrelation Threshold/K/MinF0/MaxF0, both Calibrate buttons, diagnostic curve toggles (A, U, V, Corr) |
| **Pitch (advanced)** | F0 algorithm (RAPT), frame shift, sample rate, F0 min/max range, voicing threshold, normalization (max / min_max / mean), interpolation (Linear/Cubic/Akima/Monotone), smoothing (Moving Average/Median/Gaussian/Spline) with window/sigma/penalty controls |
| **Pitch Log (advanced)** | Median smoothing window, moving average size, binary transform on/off with threshold |
| **UMP (advanced)** | Smoothing type (None / MovingAverage / Median / Gaussian / Spline) with window size, sigma, and penalty controls; show/hide toggle |
| **Amplitude (advanced)** | Window/shift sizes, smoothing (MovingAverage / Median / Gaussian) with window and sigma controls; show/hide amplitude and derivative |
| **Spectrum (advanced)** | FFT length, F0 refinement toggle, log scale toggle, color scheme (Viridis / Plasma / Hot / Cool), cepstrum order, show/hide spectrum and cepstrum |
| **DP Calculation (advanced)** | Which acoustic streams feed the DTW (pitch, pitch derivative, log pitch, amplitude, amplitude derivative, spectrum, cepstrum), per-stream weights, match/insertion/deletion costs, fixed start/end alignment (morph) mode, pitch-log-as-mask, DTW distance limit for auto-rejecting noisy recordings |

Settings persist across sessions and take effect immediately (most DSP settings re-trigger analysis on the open page automatically).

---

## Key Technical Features

| Feature | Description |
|---------|-------------|
| **Constrained DTW (CDTW)** | Multi-stream alignment of user vs. reference with configurable stream weights and match/insert/delete costs. Supports both free-start/best-end (substring search) and fixed-start/fixed-end (full morph) modes. |
| **Unified Melodic Profile (UMP)** | Normalized pitch contour computed on syllable-nucleus cue points, providing a speaker-independent shape for comparison. |
| **VAD** | Voice Activity Detection with four modes: energy threshold, autocorrelation-based periodicity detection, and two hybrid combinations. Configurable auto-calibration measures background noise before each session. |
| **Pitch (F0) extraction** | RAPT algorithm via SPTK, with full normalization, interpolation, and smoothing pipeline. |
| **Spectrogram / Cepstrogram** | 2-D heat map visualizations rendered in QML using Canvas, supporting multiple color palettes (Viridis, Plasma, Hot, Cool). |
| **Statistics persistence** | Best scores, average accuracy, and full per-recording history are stored locally and surfaced across all views. |
| **DTW distance limit** | Microphone recordings whose alignment cost exceeds a configurable threshold are silently skipped, keeping only meaningful utterances in statistics. |
| **Guided training mode** | Step-by-step "Play & Listen" cycle (listen to reference → short delay → timed recording window) as an alternative to continuous VAD auto-stop. Configurable listen timeout and post-playback delay. |
| **Live waveform visualizer** | Real-time logarithmic bar graph driven by 20-sample rolling audio-level history, updating at 50 ms intervals during recording. |
| **i18n** | Full English and Russian UI translation via Qt Linguist. |

---

## Application Pages

```
Home
├── Start Training → Template Categories
│   └── [category] → [subcategory] → Template Files
│       └── [file] → Training Page → Analysis Page (advanced)
├── Categories (browse reference library)
│   └── [category] → Templates (reference samples)
├── Records (past microphone sessions)
│   └── [record] → Analysis Page
└── Settings
```

---

## Requirements

### Build Requirements

- **CMake**: 3.16 or higher
- **Qt**: 6.12 or higher with the following modules:
  - Qt Quick
  - Qt Multimedia
  - Qt Linguist Tools
- **C++ Compiler**: Supporting C++17 or higher
- **OpenMP**: For parallelized DSP routines
- **Git**: For cloning the repository and submodules

### Android Build Requirements (optional)

- **Android NDK**: 26+ (with LLVM/clang toolchain)
- **Java**: 21 (required by Qt 6.12 Gradle packaging for AAB/APK)
- **Android SDK**: compileSdk 35+, build tools 35+

### Runtime Requirements

- Operating System: Windows, Linux, macOS, or Android 8+ (API 26+)
- Audio input/output device (microphone required for training)

---

## Build Instructions

### Clone the Repository

```bash
git clone <repository-url>
cd singing-lessons-trainer
```

### Clone 3rd-Party Dependencies

The following third-party libraries are required. They are **not** included in the repository and must be fetched separately:

#### SPTK (Speech Signal Processing Toolkit 4.3)

F0 extraction (RAPT algorithm) and audio feature processing.

```bash
git clone https://github.com/sp-nitech/SPTK.git 3rdparty/SPTK
cd 3rdparty/SPTK && git checkout 68f4158 && cd ../..
```

#### ALGLIB 4.06.0

Spline smoothing for pitch and UMP profiles.

```bash
wget https://www.alglib.net/translator/re/alglib-4.06.0.cpp.gpl.zip
unzip alglib-4.06.0.cpp.gpl.zip -d 3rdparty/alglib-cpp
```

#### ten-vad

Additional VAD support (energy + autocorrelation-based).

```bash
git clone https://github.com/TEN-framework/ten-vad.git 3rdparty/ten-vad
cd 3rdparty/ten-vad && git checkout 22a3bcd && cd ../..
```

### Build Steps

#### Linux/macOS

```bash
mkdir build
cd build
cmake ..
cmake --build . --target appsinging-lessons-trainer -- -j2
```

#### Scoring regression tests (desktop)

From the repository root, after configuring the build:

```bash
cmake --build build --target tonal_error_test scoring_regression --parallel 2
ctest --test-dir build --output-on-failure
```

Tests are enabled by default (`BUILD_TESTING=ON`). They cover the power mean,
invalid comparisons, one- and two-region lessons, and self-comparison of every
bundled lesson through pitch extraction, DTW, UMP, and scoring in both nucleus-only
and full-profile modes. Test settings are isolated from saved user settings.

#### Linux AppImage

`scripts/build_appimage.sh` builds an x86_64 AppImage with the program, Qt, QML modules, the FFmpeg multimedia plugin, the OpenMP runtime, translations, `settings.ini`, and the reference recordings in `data/patterns`.

It needs the Qt **gcc_64** kit. The image runs on systems whose glibc is at least as new as the machine that built it. The microphone uses the host PulseAudio or PipeWire library.

```bash
QT_ROOT="$HOME/Qt/6.12.0" ./scripts/build_appimage.sh release
```

The image is written to:

```
build_appimage/SingingLessonsTrainer-<version>-x86_64.AppImage
```

Keep that file in a writable directory. On first launch the app copies `settings.ini` and `data/patterns` beside it. `statistics.json` and `data/records` stay there.

#### Windows

`scripts/build_windows.sh` builds a 64-bit folder and zip that includes the program, Qt, QML modules, multimedia plugins, the OpenMP runtime, `settings.ini`, and the reference recordings in `data/patterns`.

On Windows, run it from Git Bash with the Qt **MSVC 2022 64-bit** or **MinGW 64-bit** kit installed. Prefer the GCC version recorded in the Qt kit's `mkspecs/qconfig.pri` (Qt 6.12.0: GCC 15.1.0, posix/SEH). GCC 13 posix/SEH is also supported with the bundled compatibility marker for Qt's GCC 15 runtime and mandatory packaged runtime-symbol validation. On Linux it cross-compiles. 64-bit Wine (`wine64`) must be installed, and the Qt MinGW kit must sit next to the matching `gcc_64` kit.

The released `aqtinstall` 3.3.0 cannot download Qt 6.12 Windows kits. It looks for `qt6_6120/qt6_6120/Updates.xml`, while Qt publishes the MinGW kit at `qt6_6120/qt6_6120_mingw/Updates.xml`. Install aqt from git, then install the kit:

```bash
sudo apt install g++-mingw-w64-x86-64-posix binutils-mingw-w64-x86-64 wine64

python3 -m pip install --user --upgrade --force-reinstall --no-cache-dir "git+https://github.com/miurahr/aqtinstall.git"
python3 -m aqt install-qt --outputdir "$HOME/Qt" windows desktop 6.12.0 win64_mingw -m qtmultimedia qttasktree
ln -sfn win64_mingw "$HOME/Qt/6.12.0/mingw_64"
```

aqt writes the kit to `~/Qt/6.12.0/win64_mingw`; the symlink is the path the script expects. With Ubuntu 24.04's GCC 13 cross compiler installed, run:

```bash
MINGW_CXX=/usr/bin/x86_64-w64-mingw32-g++-posix QT_ROOT="$HOME/Qt/6.12.0" ./scripts/build_windows.sh release
```

The GCC 13 path emits a compatibility warning and retains Qt's C++ runtime.
The script checks imported runtime entry points before publishing the ZIP.
For a matching Linux-hosted compiler, set `MINGW_CXX` to its actual path.
When switching compilers, move the previous `build_windows` directory aside
first. Qt's downloadable Windows-hosted compiler is not a native Linux cross compiler.

The zip is written to:

```
build_windows/SingingLessonsTrainer-<version>-win64.zip
```

Extract it to a writable directory and run `SingingLessonsTrainer.exe`. Settings, recordings, and the reference templates in `data/patterns` are stored in that folder, beside the program.

To compile on Windows without packaging, from a Visual Studio 2022 x64 prompt:

```bash
cmake -G "Visual Studio 17 2022" -A x64 -S . -B build
cmake --build build --config Release --target appsinging-lessons-trainer
```

#### Android (arm64-v8a)

```bash
# Requires Android NDK + SDK and JDK 21
chmod +x scripts/build_android.sh
./scripts/build_android.sh
```

The script produces an APK and an Android App Bundle (`.aab`). Release AAB:

`build_android_arm64-v8a/android-build/build/outputs/bundle/release/android-build-release.aab`

See `scripts/android_build_guide.md` for signing, target SDK 36, and Play Console steps.

This app is not published. Package `by.intoncore.singinglessonstrainer`, version `0.1.0`, `versionCode` 1. Google Play uploads are built from annotated git tags (`MAJOR.MINOR.PATCH`). Increment `QT_ANDROID_VERSION_CODE` and create a new tag for every Play AAB.

An emulator launch script is also available:

```bash
./scripts/run_emulator.sh
./scripts/run_emulator.sh --gesture    # Pixel 7a with gesture navigation
./scripts/run_emulator.sh --tablet 7    # Play 7-inch tablet screenshots
./scripts/run_emulator.sh --tablet 10   # Play 10-inch tablet screenshots
./scripts/run_emulator.sh --screenshot home
```

Use `--logcat` mode to stream logs from a running device:

```bash
./scripts/run_emulator.sh --logcat
```

### Run the Application

After building, the executable will be located in the build directory:

- **Linux/macOS**: `./appsinging-lessons-trainer`
- **Windows**: `Release\appsinging-lessons-trainer.exe`

Packaging scripts write:

- **Windows**: `SingingLessonsTrainer-<version>-win64.zip` (portable; unzip and run `SingingLessonsTrainer.exe`)
- **Linux**: `SingingLessonsTrainer-<version>-x86_64.AppImage` (make it executable and run it)

Desktop settings for a local Linux or macOS build are in `build/by.intoncore/SingingLessonsTrainer`. A Windows build keeps them beside the executable.

---

## Project Structure

```
singing-lessons-trainer/
├── src/
│   ├── api/                            # QML-exposed C++ backends
│   │   ├── audioapi.{h,cpp}           # Microphone recording, VAD, audio level
│   │   ├── wavfileapi.{h,cpp}         # WAV loading, pitch/amplitude/spectrum/UMP/DTW
│   │   ├── analysisapi.{h,cpp}        # UMP comparison, shape similarity
│   │   ├── fileapi.{h,cpp}            # File system browsing
│   │   ├── statisticsapi.{h,cpp}      # Score persistence and history
│   │   ├── settingsapi.{h,cpp}        # All settings exposed to QML
│   │   ├── qmllogger.{h,cpp}          # QML-side logging bridge
│   │   └── helpers/                    # AppSettings struct, load/save, statistics
│   └── services/                       # DSP business logic
│       ├── cdtwservice.{h,cpp}        # Constrained DTW alignment
│       ├── pitchservice.{h,cpp}       # F0 extraction (RAPT via SPTK)
│       ├── umpservice.{h,cpp}         # Unified Melodic Profile computation
│       ├── specservice.{h,cpp}        # Spectrum / cepstrum
│       ├── amplitudeservice.{h,cpp}
│       ├── vadautocorrelationservice.{h,cpp}
│       ├── vadenergryservice.{h,cpp}
│       ├── dpservice.{h,cpp}          # DP stream combination
│       ├── wavfileservice.{h,cpp}     # WAV file I/O
│       └── helpers/                    # Vector utils, interpolation, smoothing, normalization, file logger
├── ui/
│   ├── pages/                          # Application screens (QML)
│   │   ├── HomePage.qml
│   │   ├── TrainingPage.qml
│   │   ├── TemplatePage.qml            # Advanced analysis
│   │   ├── TemplateCategoriesPage.qml
│   │   ├── TemplateFilesPage.qml
│   │   ├── TemplatesPage.qml           # Reference samples browser
│   │   ├── CategoriesPage.qml
│   │   ├── RecordsPage.qml
│   │   ├── RecordingPage.qml
│   │   └── SettingsPage.qml
│   ├── components/                     # Reusable QML components
│   └── utils/                          # Theme, icons, scale helpers, logger
│       ├── AppScale.qml
│       ├── Icons.qml
│       ├── Logger.qml
│       └── Theme.qml
├── res/                                # Qt resource files
│   ├── fonts/                          # Font Awesome 7 (brands, regular, solid)
│   ├── images/                         # PNG assets (wave.png)
│   ├── src/                            # C++ source resources (api/, helpers/, services/)
│   └── ui/                             # QML resource copies (components/, pages/, utils/)
├── i18n/                               # Translation files (EN, RU)
├── android/                            # Android packaging
│   ├── AndroidManifest.xml
│   └── res/values/styles.xml
├── scripts/                            # Android, Windows, and Linux AppImage builds
│   ├── build_android.sh
│   ├── build_appimage.sh
│   ├── build_windows.sh
│   ├── run_emulator.sh
│   └── android_build_guide.md
├── docs/                               # Documentation
│   ├── data_flow.md
│   ├── settings_guide_ru.md
│   └── ui_screens.md
├── data/
│   ├── patterns/                       # Reference WAV templates (organized in folders)
│   └── records/                        # User microphone recordings
├── 3rdparty/
│   ├── SPTK/                           # Speech Signal Processing Toolkit 4.3
│   ├── alglib-cpp/                     # ALGLIB 4.06.0 (spline math)
│   └── ten-vad/                        # Local VAD package
├── CMakeLists.txt
├── settings.ini                        # Default user preferences
└── README.md
```

---

## License

The application's own source files are offered under the [MIT License](LICENSE).
The built executable also incorporates GPL-licensed ALGLIB, so distribution of
the combined executable is subject to the GNU GPL. Qt is dynamically linked
under LGPLv3. See [Open-source notices](licenses/THIRD_PARTY_NOTICES.md) for
complete attributions, source availability, and Qt relinking information.

---

## Third-Party Libraries

| Library | Purpose |
|---------|---------|
| **[SPTK](https://github.com/sp-nitech/SPTK)** (Speech Signal Processing Toolkit 4.3) | F0 extraction (RAPT algorithm), audio feature processing |
| **[ALGLIB](https://www.alglib.net/)** 4.06.0 | Spline smoothing for pitch and UMP profiles |
| **[Font Awesome](https://fontawesome.com/)** (Free 7.2.0) | Icon font used throughout the UI |
| **[ten-vad](https://github.com/TEN-framework/ten-vad)** | Vendored for evaluation; not linked into the current app |

---

## Authors

- **Boris Lobanov** — Scientific — [LinkedIn](https://www.linkedin.com/in/boris-lobanov-50628384/)
- **Vladimir Zhitko** — Development — [LinkedIn](https://www.linkedin.com/in/zhitko-vladimir-92662255/)
