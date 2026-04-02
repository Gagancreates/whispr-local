import sys
import threading
import time

from recorder import Recorder
from transcriber import Transcriber
from hotkey import SpaceHook
from overlay import Overlay
import injector

# ── globals ──────────────────────────────────────────────────────────────────
recorder = Recorder()
transcriber = Transcriber()
overlay = Overlay()
_busy = False  # prevent overlapping recordings

# ── callbacks ─────────────────────────────────────────────────────────────────
def on_hold_start():
    global _busy
    if _busy:
        return
    _busy = True
    overlay.show_recording()
    recorder.start()

def on_hold_end():
    global _busy
    audio = recorder.stop()
    overlay.show_processing()

    text = transcriber.transcribe(audio)
    overlay.hide()

    if text:
        # Small delay so focus returns to the target window after key-up
        time.sleep(0.05)
        injector.inject(text)

    _busy = False

# ── tray ──────────────────────────────────────────────────────────────────────
def build_tray():
    from pystray import Icon, Menu, MenuItem
    from PIL import Image, ImageDraw

    # Draw a simple mic icon (circle with stem)
    size = 64
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # mic body
    d.ellipse([20, 4, 44, 36], fill="#ffffff")
    # mic stem
    d.rectangle([29, 36, 35, 50], fill="#ffffff")
    # base
    d.ellipse([22, 46, 42, 56], fill="#ffffff")
    d.ellipse([26, 49, 38, 54], fill=(0, 0, 0, 0))

    def on_quit(icon, item):
        hook.stop()
        icon.stop()
        sys.exit(0)

    icon = Icon(
        "whispr",
        img,
        "Whispr Local",
        menu=Menu(MenuItem("Quit", on_quit)),
    )
    return icon

# ── main ──────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("[whispr] starting overlay...")
    overlay.start()
    time.sleep(0.3)  # let tkinter thread initialize

    print("[whispr] installing spacebar hook...")
    hook = SpaceHook(on_hold_start=on_hold_start, on_hold_end=on_hold_end)
    hook.start()

    print("[whispr] running — hold SPACE to dictate, right-click tray to quit")

    tray = build_tray()
    tray.run()  # blocks main thread; everything else is daemon threads
