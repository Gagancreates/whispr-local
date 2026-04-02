import time
import pyperclip
import keyboard

def inject(text: str):
    if not text:
        return

    # Add a leading space if needed — matches Wispr Flow behavior
    # (cursor is usually right after last word, so we add a space before)
    text_to_inject = text

    prev = ""
    try:
        prev = pyperclip.paste()
    except Exception:
        pass

    try:
        pyperclip.copy(text_to_inject)
        time.sleep(0.05)
        keyboard.send("ctrl+v")
        time.sleep(0.1)
    finally:
        # Restore clipboard after a short delay
        def restore():
            time.sleep(0.3)
            try:
                pyperclip.copy(prev)
            except Exception:
                pass

        import threading
        threading.Thread(target=restore, daemon=True).start()
