import time
import threading
import keyboard
import config

class SpaceHook:
    """
    Intercepts the spacebar globally.
    - Tap (< HOLD_THRESHOLD): passes the space through normally.
    - Hold (>= HOLD_THRESHOLD): triggers on_hold_start / on_hold_end callbacks.
    """

    def __init__(self, on_hold_start, on_hold_end):
        self.on_hold_start = on_hold_start
        self.on_hold_end = on_hold_end

        self._press_time = None
        self._holding = False
        self._timer = None
        self._hook = None

    def start(self):
        # suppress=True prevents space from reaching other apps while hooked
        self._hook = keyboard.hook_key("space", self._on_event, suppress=True)

    def stop(self):
        if self._hook:
            keyboard.unhook(self._hook)
            self._hook = None

    def _on_event(self, event):
        if event.event_type == keyboard.KEY_DOWN:
            if self._press_time is not None:
                # already pressed (key repeat), ignore
                return
            self._press_time = time.time()
            self._holding = False
            # Schedule hold activation
            self._timer = threading.Timer(config.HOLD_THRESHOLD, self._activate_hold)
            self._timer.start()

        elif event.event_type == keyboard.KEY_UP:
            if self._press_time is None:
                return
            held_for = time.time() - self._press_time
            self._press_time = None

            if self._timer:
                self._timer.cancel()
                self._timer = None

            if self._holding:
                # Was a proper hold — fire end callback
                self._holding = False
                threading.Thread(target=self.on_hold_end, daemon=True).start()
            else:
                # Was just a tap — emit a real space
                keyboard.send("space")

    def _activate_hold(self):
        if self._press_time is None:
            return  # released before threshold hit
        self._holding = True
        threading.Thread(target=self.on_hold_start, daemon=True).start()
