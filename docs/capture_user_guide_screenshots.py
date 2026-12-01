#!/usr/bin/env python3
"""Capture the Singing Lessons Trainer screens used by the user guides.

Run from a desktop session, after the app has been built:

    python3 docs/capture_user_guide_screenshots.py en
    python3 docs/capture_user_guide_screenshots.py ru

Needs xdotool, ImageMagick import, pactl, wpctl, Pillow, and numpy.
The app is copied to a temporary directory so the build's lessons and
settings are left alone. The result shot opens a slightly pitch-bent
copy of the lesson through the Open button. Pictures are written to
docs/images/<lang>/.

Settings come from the shipped settings.ini. The only changes are the
guide language and a light theme, so the pictures do not follow the
desktop theme.

Shots:

    01-home.png            Practice studio
    02-library.png         Three lesson folders
    03-lessons.png         Lessons inside a folder
    04-lesson.png          Play & Listen, before the take
    05-lesson-result.png   Similarity, tonal error, and both curves
    06-recordings.png      My recordings
    07-settings.png        Settings
"""

import math
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import wave

import numpy as np
from PIL import Image

LANG = sys.argv[1] if len(sys.argv) > 1 else "en"
if LANG not in ("en", "ru"):
    raise SystemExit("usage: capture_user_guide_screenshots.py [en|ru]")

DOCS = os.path.dirname(os.path.abspath(__file__))
PROJECT = os.path.dirname(DOCS)
BUILD = os.path.join(PROJECT, "build")
IMAGES = os.path.join(DOCS, "images", LANG)
DATA_REL = os.path.join("by.intoncore", "SingingLessonsTrainer")
# Bundled primary color, stainless steel, used by the round lesson button.
STEEL = (0x53, 0x5F, 0x70)
# The take curve. A few percent of pitch bend keeps both lines visible.
ORANGE = (0xD5, 0x5E, 0x00)
TEMPLATE = os.path.join(
    PROJECT,
    "data",
    "patterns",
    "1 Useful singing examples",
    "Musical singing",
    "Alt",
    "(1 Staccato)  Do, Re, Mi, Fa, Sol, Fa, Mi, Re, Do,.wav",
)


def run(args, check=True):
    return subprocess.run(
        args,
        check=check,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )


def qt_library_dir():
    """Directory with libQt6Multimedia. The binary's old Qt path may be gone."""
    binary = os.path.join(BUILD, "appsinging-lessons-trainer")
    linked = run(["readelf", "-d", binary], check=False)
    for line in linked.stdout.splitlines():
        if "RUNPATH" not in line and "RPATH" not in line:
            continue
        match = re.search(r"\[([^\]]+)\]", line)
        if not match:
            continue
        for part in match.group(1).split(":"):
            if part and os.path.isfile(os.path.join(part, "libQt6Multimedia.so.6")):
                return part
    found = []
    root = os.path.expanduser("~/Qt")
    if os.path.isdir(root):
        for dirpath, _dirnames, filenames in os.walk(root):
            if "libQt6Multimedia.so.6" in filenames and dirpath.endswith(os.path.join("gcc_64", "lib")):
                found.append(dirpath)
    if not found:
        return None

    def version_key(path):
        for part in path.split(os.sep):
            if re.fullmatch(r"\d+(?:\.\d+)+", part):
                return tuple(int(piece) for piece in part.split("."))
        return (0,)

    return max(found, key=version_key)


def write_near_copy(source, dest):
    """The lesson, with a slow pitch bend of a few percent.

    The length stays the same. A constant shift would disappear once both
    curves are normalized, so the bend goes sharp and flat across the phrase.
    """
    if not os.path.isfile(source):
        raise SystemExit(f"lesson template is missing: {source}")
    with wave.open(source, "rb") as handle:
        if handle.getnchannels() != 1 or handle.getsampwidth() != 2:
            raise SystemExit(f"expected mono 16-bit WAV: {source}")
        rate = handle.getframerate()
        samples = np.frombuffer(handle.readframes(handle.getnframes()), dtype=np.int16).astype(np.float64)
    count = samples.size
    if count < 8:
        raise SystemExit(f"lesson template is too short: {source}")
    position = np.arange(count)
    speed = 1.0 + 0.04 * np.sin(2 * math.pi * position / count)
    source_pos = np.cumsum(speed)
    source_pos *= (count - 2) / source_pos[-1]
    left = np.floor(source_pos).astype(np.int32)
    fraction = source_pos - left
    bent = samples[left] * (1.0 - fraction) + samples[left + 1] * fraction
    pcm = np.clip(bent, -32767, 32767).astype(np.int16)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with wave.open(dest, "w") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(rate)
        handle.writeframes(pcm.tobytes())


def prepare_sandbox(root):
    binary = os.path.join(BUILD, "appsinging-lessons-trainer")
    if not os.path.isfile(binary):
        raise SystemExit(f"build the app first: {binary} is missing")
    destination = os.path.join(root, "appsinging-lessons-trainer")
    shutil.copy2(binary, destination)
    os.chmod(destination, 0o755)
    for name in ("inton-trainer-2_en.qm", "inton-trainer-2_ru.qm"):
        source = os.path.join(BUILD, name)
        if os.path.isfile(source):
            shutil.copy2(source, os.path.join(root, name))
    shipped = os.path.join(PROJECT, "settings.ini")
    if not os.path.isfile(shipped):
        raise SystemExit(f"shipped settings are missing: {shipped}")
    data = os.path.join(root, DATA_REL)
    os.makedirs(data, exist_ok=True)
    shutil.copy2(shipped, os.path.join(data, "settings.base.ini"))
    patterns = os.path.join(PROJECT, "data", "patterns")
    if not os.path.isdir(patterns):
        raise SystemExit(f"lesson library is missing: {patterns}")
    os.makedirs(os.path.join(data, "data", "records"), exist_ok=True)
    test_dir = os.path.join(data, "data", "test")
    os.makedirs(test_dir, exist_ok=True)
    os.symlink(patterns, os.path.join(data, "data", "patterns"))
    write_near_copy(TEMPLATE, os.path.join(test_dir, "guide-take.wav"))
    write_near_copy(TEMPLATE, os.path.join(root, "guide-take.wav"))


def patch_settings(root):
    base = os.path.join(root, DATA_REL, "settings.base.ini")
    text = open(base, encoding="utf-8", errors="surrogateescape").read()
    lines = text.splitlines(keepends=True)
    out = []
    in_general = False
    wanted = {
        "language": LANG,
        "theme": "light",
    }
    seen = set()
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("[") and stripped.endswith("]"):
            in_general = stripped == "[%General]"
        if in_general:
            key = stripped.split("=", 1)[0]
            if key in wanted:
                line = f"{key}={wanted[key]}\n"
                seen.add(key)
        out.append(line)
    missing = set(wanted) - seen
    if missing:
        raise SystemExit(f"settings keys missing from {base}: {missing}")
    path = os.path.join(root, DATA_REL, "settings.ini")
    open(path, "w", encoding="utf-8", errors="surrogateescape").write("".join(out))


def near(color, target, tolerance):
    return all(abs(channel - aim) <= tolerance for channel, aim in zip(color, target))


def steel_button(color):
    return near(color, STEEL, 24)


def mean_diff(path_a, path_b):
    first = Image.open(path_a).convert("RGB")
    second = Image.open(path_b).convert("RGB")
    if first.size != second.size:
        return 999.0
    left, right = first.load(), second.load()
    width, height = first.size
    total = 0
    count = 0
    for y in range(0, height, 3):
        for x in range(0, width, 3):
            total += sum(abs(channel - other) for channel, other in zip(left[x, y], right[x, y]))
            count += 3
    return total / max(1, count)


def components(path, predicate, y0=0.0, y1=1.0, x0=0.0, x1=1.0, step=2):
    image = Image.open(path).convert("RGB")
    width, height = image.size
    pixels = image.load()
    parent = {}

    def find(point):
        while parent[point] != point:
            parent[point] = parent[parent[point]]
            point = parent[point]
        return point

    def union(left, right):
        left, right = find(left), find(right)
        if left != right:
            parent[right] = left

    matched = []
    y_start, y_end = int(height * y0), int(height * y1)
    x_start, x_end = int(width * x0), int(width * x1)
    for y in range(y_start, y_end, step):
        for x in range(x_start, x_end, step):
            if predicate(pixels[x, y]):
                parent[(x, y)] = (x, y)
                matched.append((x, y))
    for x, y in matched:
        for neighbor in ((x - step, y), (x, y - step), (x - step, y - step), (x + step, y - step)):
            if neighbor in parent:
                union((x, y), neighbor)
    groups = {}
    for point in matched:
        groups.setdefault(find(point), []).append(point)
    found = []
    for points in groups.values():
        xs = [point[0] for point in points]
        ys = [point[1] for point in points]
        found.append({
            "cx": sum(xs) / len(points),
            "cy": sum(ys) / len(points),
            "n": len(points),
            "x0": min(xs),
            "y0": min(ys),
            "x1": max(xs),
            "y1": max(ys),
        })
    return found


def has_recording(path):
    """A recordings card has a red delete control. An empty list does not."""
    image = Image.open(path).convert("RGB")
    width, height = image.size
    pixels = image.load()
    hits = 0
    for y in range(int(height * 0.08), int(height * 0.45), 2):
        for x in range(int(width * 0.55), int(width * 0.98), 2):
            red, green, blue = pixels[x, y]
            if red > 160 and green < 80 and blue < 90:
                hits += 1
    return hits > 20


def has_recording(path):
    """A recordings card has a red delete control. An empty list does not."""
    image = Image.open(path).convert("RGB")
    width, height = image.size
    pixels = image.load()
    hits = 0
    for y in range(int(height * 0.08), int(height * 0.45), 2):
        for x in range(int(width * 0.55), int(width * 0.98), 2):
            red, green, blue = pixels[x, y]
            if red > 160 and green < 80 and blue < 90:
                hits += 1
    return hits > 20


def orange_curve(path):
    """True once the take curve has been drawn. The reference is purple."""
    image = Image.open(path).convert("RGB")
    width, height = image.size
    pixels = image.load()
    hits = 0
    for y in range(int(height * 0.18), int(height * 0.78), 2):
        for x in range(int(width * 0.08), int(width * 0.92), 2):
            if near(pixels[x, y], ORANGE, 40):
                hits += 1
    return hits > 30


def play_button(path):
    """The round Play & Listen control, not the small microphone on Home."""
    matches = []
    for comp in components(path, steel_button, y0=0.25, y1=0.92):
        width = comp["x1"] - comp["x0"]
        height = comp["y1"] - comp["y0"]
        if comp["n"] < 200 or width < 64 or height < 64:
            continue
        if not 0.75 <= width / max(1, height) <= 1.35:
            continue
        matches.append(comp)
    if not matches:
        return None
    matches.sort(key=lambda comp: comp["n"])
    return matches[-1]


def content_rows(path):
    """List cards, measured against the page background at the top left."""
    image = Image.open(path).convert("RGB")
    width, height = image.size
    pixels = image.load()
    background = pixels[12, 12]

    def differs(x, y):
        # Cards are only slightly darker than the page, about (249, 249, 255).
        return sum(abs(channel - base) for channel, base in zip(pixels[x, y], background)) > 12

    bands = []
    y = int(height * 0.16)
    limit = int(height * 0.84)
    while y < limit:
        hits = sum(1 for x in range(int(width * 0.08), int(width * 0.92), 4) if differs(x, y))
        if hits >= 18:
            start = y
            while y < limit:
                hits = sum(1 for x in range(int(width * 0.08), int(width * 0.92), 4) if differs(x, y))
                if hits < 18:
                    break
                y += 2
            # Search fields are about 56 px. Lesson cards are about 100 px.
            if y - start >= 80:
                bands.append((start, y, width))
        y += 2
    return bands


def publish(path):
    os.makedirs(IMAGES, exist_ok=True)
    image = Image.open(path).convert("RGB")
    height = round(image.height * 600 / image.width)
    destination = os.path.join(IMAGES, os.path.basename(path).split("-", 1)[1])
    image.resize((600, height), Image.Resampling.LANCZOS).save(destination, "PNG", optimize=True)
    print("guide image", destination)


class App:
    def __init__(self, root):
        self.root = root
        self.exe = os.path.join(root, "appsinging-lessons-trainer")
        self.shots = os.path.join(root, "shots")
        os.makedirs(self.shots, exist_ok=True)
        self.proc = None
        self.wid = None
        self.pulse_modules = []
        self.old_source = None
        self.old_wp_source = None

    def audio_source_id(self, label):
        status = run(["wpctl", "status"]).stdout.split("Video", 1)[0]
        in_sources = False
        for line in status.splitlines():
            if "Sources:" in line and "endpoints" not in line:
                in_sources = True
                continue
            if in_sources and "Source endpoints" in line:
                break
            if not in_sources:
                continue
            if label == "*" and "*" not in line:
                continue
            if label != "*" and label not in line:
                continue
            match = re.search(r"(\d+)\.", line)
            if match:
                return match.group(1)
        return None

    def setup_audio(self):
        self.old_source = run(["pactl", "get-default-source"]).stdout.strip()
        self.old_wp_source = self.audio_source_id("*")
        sink = run([
            "pactl", "load-module", "module-null-sink",
            "sink_name=slt_guide",
            "sink_properties=device.description=SLTGuide",
        ]).stdout.strip().splitlines()[-1].strip()
        source = run([
            "pactl", "load-module", "module-remap-source",
            "master=slt_guide.monitor",
            "source_name=slt_mic",
            "source_properties=device.description=SLTMic",
        ]).stdout.strip().splitlines()[-1].strip()
        self.pulse_modules = [source, sink]
        time.sleep(0.4)
        mic_id = self.audio_source_id("SLTMic")
        if not mic_id:
            raise SystemExit("SLTMic did not appear in wpctl status")
        run(["wpctl", "set-default", mic_id])
        run(["pactl", "set-default-source", "slt_mic"])
        print("virtual mic", mic_id, "was", self.old_source, self.old_wp_source)

    def restore_audio(self):
        if self.old_source:
            run(["pactl", "set-default-source", self.old_source], check=False)
        if self.old_wp_source:
            run(["wpctl", "set-default", self.old_wp_source], check=False)
        for module in self.pulse_modules:
            run(["pactl", "unload-module", module], check=False)
        self.pulse_modules = []
        if self.old_source:
            run(["pactl", "set-default-source", self.old_source], check=False)
        if self.old_wp_source:
            run(["wpctl", "set-default", self.old_wp_source], check=False)

    def launch(self):
        env = os.environ.copy()
        env["DISPLAY"] = os.environ.get("DISPLAY", ":0.0")
        env["PULSE_SOURCE"] = "slt_mic"
        env["QT_SCALE_FACTOR"] = "1"
        env["QT_AUTO_SCREEN_SCALE_FACTOR"] = "0"
        qt_lib = qt_library_dir()
        if qt_lib:
            env["LD_LIBRARY_PATH"] = qt_lib + (
                ":" + env["LD_LIBRARY_PATH"] if env.get("LD_LIBRARY_PATH") else ""
            )
            kit = os.path.dirname(qt_lib)
            env["QT_PLUGIN_PATH"] = os.path.join(kit, "plugins")
            env["QML_IMPORT_PATH"] = os.path.join(kit, "qml")
            print("Qt", qt_lib)
        self.proc = subprocess.Popen(
            [self.exe],
            cwd=self.root,
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        deadline = time.time() + 15
        while time.time() < deadline:
            result = run(["xdotool", "search", "--pid", str(self.proc.pid), "--onlyvisible"], check=False)
            ids = [line for line in result.stdout.split() if line]
            if ids:
                self.wid = ids[-1]
                break
            time.sleep(0.2)
        if not self.wid:
            raise SystemExit("app window did not appear")
        run(["xdotool", "windowmove", self.wid, "40", "30"])
        run(["xdotool", "windowsize", self.wid, "640", "950"])
        run(["xdotool", "windowactivate", "--sync", self.wid])
        time.sleep(0.8)
        print("window", self.wid)

    def close(self):
        if self.proc and self.proc.poll() is None:
            self.proc.send_signal(signal.SIGTERM)
            try:
                self.proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.proc.kill()
        self.proc = None

    def capture(self, name):
        run(["xdotool", "windowactivate", "--sync", self.wid])
        time.sleep(0.35)
        path = os.path.join(self.shots, f"{LANG}-{name}.png")
        run(["import", "-window", self.wid, path])
        print("saved", path)
        if not name.startswith("_"):
            publish(path)
        return path

    def click_xy(self, x, y):
        run(["xdotool", "mousemove", "--window", self.wid, str(int(x)), str(int(y)), "click", "1"])
        time.sleep(0.45)

    def nav(self, which):
        path = self.capture("_navtmp")
        image = Image.open(path)
        width, height = image.size
        x = {"home": 0.125, "library": 0.375, "recordings": 0.625, "settings": 0.875}[which] * width
        y = height - 40
        print("nav", which, int(x), int(y), width, height)
        self.click_xy(x, y)

    def click_first_row(self, path):
        rows = content_rows(path)
        if not rows:
            raise SystemExit(f"no list rows in {path}")
        top, bottom, width = rows[0]
        x, y = int(width * 0.45), (top + bottom) // 2
        print(f"row y={y} band={top}-{bottom}")
        self.click_xy(x, y)

    def open_lesson(self):
        """Walk folders until the Play & Listen button is on screen."""
        step = 0
        listing = self.capture(f"_browse{step}")
        lessons = None
        for _ in range(5):
            if play_button(listing):
                if lessons is None:
                    raise SystemExit("lesson opened before a lesson list was captured")
                return lessons, listing
            lessons = listing
            self.click_first_row(listing)
            time.sleep(0.6)
            step += 1
            opened = self.capture(f"_browse{step}")
            if mean_diff(listing, opened) < 3:
                raise SystemExit("list row click did not open the next page")
            listing = opened
        raise SystemExit("did not reach a lesson")

    def open_test_file(self, wav_path):
        """Open the bent lesson through the bottom-bar Open button."""
        path = self.capture("_before-open")
        image = Image.open(path)
        width, height = image.size
        x, y = int(width * 0.9), height - 40
        print("nav open", x, y, width, height)
        before = set(run(["xdotool", "search", "--onlyvisible", "."], check=False).stdout.split())
        self.click_xy(x, y)
        time.sleep(1.0)
        after = set(run(["xdotool", "search", "--onlyvisible", "."], check=False).stdout.split())
        new_windows = [wid for wid in after - before if wid != self.wid]
        print("dialog windows", new_windows)
        if not new_windows:
            raise SystemExit("file dialog did not open")
        dialog = new_windows[-1]
        run(["xdotool", "windowactivate", "--sync", dialog])
        time.sleep(0.3)
        # GTK and the Qt dialog both accept a typed path.
        run(["xdotool", "key", "--window", dialog, "ctrl+l"])
        time.sleep(0.2)
        run(["xdotool", "type", "--window", dialog, "--delay", "12", wav_path])
        run(["xdotool", "key", "--window", dialog, "Return"])
        time.sleep(0.8)
        still = run(["xdotool", "search", "--onlyvisible", "."], check=False).stdout.split()
        if dialog in still:
            shot = os.path.join(self.shots, f"{LANG}-_dialog.png")
            run(["import", "-window", dialog, shot], check=False)
            print("dialog still open, saved", shot)
            run(["xdotool", "key", "--window", dialog, "Return"])
            time.sleep(0.6)
        deadline = time.time() + 20
        while time.time() < deadline:
            time.sleep(0.6)
            probe = self.capture("_resultprobe")
            if orange_curve(probe):
                time.sleep(0.8)
                return
        raise SystemExit("opened file did not draw the take curve")


def main():
    sandbox = tempfile.mkdtemp(prefix="slt-guide-")
    print("sandbox", sandbox)
    prepare_sandbox(sandbox)
    patch_settings(sandbox)
    app = App(sandbox)
    player = None
    try:
        app.launch()
        home = app.capture("01-home")
        app.nav("library")
        # Autocalibration listens for about a second before the library opens.
        time.sleep(2.4)
        library = app.capture("02-library")
        if mean_diff(home, library) < 4:
            raise SystemExit("library did not open")
        lessons, _lesson = app.open_lesson()
        named = os.path.join(app.shots, f"{LANG}-03-lessons.png")
        shutil.copy2(lessons, named)
        publish(named)
        app.capture("04-lesson")
        take = os.path.join(sandbox, DATA_REL, "data", "test", "guide-take.wav")
        app.open_test_file(take)
        app.capture("05-lesson-result")
        # Leave the lesson first. While it is open the bottom bar has a fifth
        # Open button, so the four section positions no longer match.
        app.click_xy(36, 48)
        time.sleep(0.6)
        app.nav("recordings")
        time.sleep(0.6)
        # Open does not save a take, so this list stays empty. Keep the
        # previous guide picture instead of replacing it with the empty page.
        recordings = app.capture("_recordings")
        if has_recording(recordings):
            named = os.path.join(app.shots, f"{LANG}-06-recordings.png")
            shutil.copy2(recordings, named)
            publish(named)
        else:
            print("recordings list is empty; left the previous 06-recordings.png")
        app.nav("settings")
        time.sleep(0.5)
        app.capture("07-settings")
    finally:
        if player and player.poll() is None:
            player.kill()
        app.close()
        app.restore_audio()
        print("left sandbox at", sandbox)


if __name__ == "__main__":
    main()
