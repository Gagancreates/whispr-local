import numpy as np
from faster_whisper import WhisperModel
import config

class Transcriber:
    def __init__(self):
        print(f"[whispr] loading model '{config.MODEL_SIZE}'...")
        self._model = WhisperModel(
            config.MODEL_SIZE,
            device="cpu",
            compute_type="int8",
        )
        print("[whispr] model ready")

    def transcribe(self, audio: np.ndarray) -> str:
        if audio is None or len(audio) == 0:
            return ""
        segments, _ = self._model.transcribe(
            audio,
            language="en",
            beam_size=5,
            vad_filter=True,
        )
        text = " ".join(seg.text.strip() for seg in segments).strip()
        return text
