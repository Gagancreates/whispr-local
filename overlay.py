import tkinter as tk
import threading

class Overlay:
    def __init__(self):
        self._root = None
        self._thread = None
        self._state = "hidden"  # hidden | recording | processing
        self._after_id = None
        self._dot_visible = True

    def _build(self):
        self._root = tk.Tk()
        self._root.overrideredirect(True)
        self._root.attributes("-topmost", True)
        self._root.attributes("-alpha", 0.92)
        self._root.configure(bg="#1a1a1a")

        # Position: bottom-center of screen
        sw = self._root.winfo_screenwidth()
        sh = self._root.winfo_screenheight()
        w, h = 180, 44
        x = (sw - w) // 2
        y = sh - h - 60
        self._root.geometry(f"{w}x{h}+{x}+{y}")

        self._label = tk.Label(
            self._root,
            text="",
            font=("Segoe UI", 13),
            bg="#1a1a1a",
            fg="#ffffff",
            pady=8,
        )
        self._label.pack(expand=True)

        self._root.withdraw()
        self._root.mainloop()

    def start(self):
        self._thread = threading.Thread(target=self._build, daemon=True)
        self._thread.start()

    def _show_recording(self):
        if not self._root:
            return
        self._root.deiconify()
        self._dot_visible = True
        self._blink()

    def _blink(self):
        if self._state != "recording":
            return
        self._dot_visible = not self._dot_visible
        dot = "⏺" if self._dot_visible else "  "
        self._label.config(text=f"{dot}  Listening...", fg="#ff4444")
        self._after_id = self._root.after(500, self._blink)

    def _show_processing(self):
        if not self._root:
            return
        if self._after_id:
            self._root.after_cancel(self._after_id)
        self._label.config(text="⟳  Transcribing...", fg="#aaaaaa")
        self._root.deiconify()

    def _hide(self):
        if not self._root:
            return
        if self._after_id:
            self._root.after_cancel(self._after_id)
        self._root.withdraw()

    def show_recording(self):
        self._state = "recording"
        if self._root:
            self._root.after(0, self._show_recording)

    def show_processing(self):
        self._state = "processing"
        if self._root:
            self._root.after(0, self._show_processing)

    def hide(self):
        self._state = "hidden"
        if self._root:
            self._root.after(0, self._hide)
