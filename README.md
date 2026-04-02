# whispr-local

A local, always-on voice dictation tool for Windows. Hold spacebar to record, release to transcribe. Text is injected wherever your cursor is. No internet, no account, runs entirely on your machine.

Built as an open-source alternative to Wispr Flow.

## How it works

- Hold spacebar for 300ms or more to start recording
- A small overlay appears at the bottom of the screen while listening
- Release spacebar to stop and transcribe
- Transcribed text is pasted at your cursor position
- Tap spacebar normally still works as expected

## Requirements

- Windows 10 or 11
- Python 3.9 or higher
- A microphone

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Run:

```bash
python main.py
```

On first run, the Whisper model will be downloaded and cached (~250MB for small). Subsequent launches are fast.

A mic icon will appear in the system tray. Right-click it to quit.

## Configuration

Edit `config.py` to change settings:

```python
MODEL_SIZE = "small"   # tiny, base, small, medium, large-v3
HOLD_THRESHOLD = 0.3   # seconds before tap becomes a recording
SAMPLE_RATE = 16000    # whisper expects 16kHz
DEVICE = None          # None uses system default mic
```

Available models:

| Model | Size | Notes |
|---|---|---|
| tiny | 75MB | Fastest, lower accuracy |
| base | 150MB | Fast, decent accuracy |
| small | 250MB | Good balance (default) |
| medium | 770MB | High accuracy, slower |
| large-v3 | 1.5GB | Best accuracy, slow on CPU |

## GPU acceleration

If you have an Nvidia GPU, edit `transcriber.py`:

```python
self._model = WhisperModel(
    config.MODEL_SIZE,
    device="cuda",
    compute_type="float16",
)
```

## Stack

- [faster-whisper](https://github.com/SYSTRAN/faster-whisper) for local transcription
- [keyboard](https://github.com/boppreh/keyboard) for global hotkey interception
- [sounddevice](https://python-sounddevice.readthedocs.io/) for audio capture
- [pystray](https://github.com/moses-palmer/pystray) for the system tray icon
- tkinter for the overlay HUD
