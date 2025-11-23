from faster_whisper import WhisperModel
from pydub import AudioSegment
import os

# Initialize model once (base is faster, you can try "small" too)
# Use int8 quantization for speed
model = WhisperModel("base", device="cpu", compute_type="int8")

CHUNK_DURATION_MS = 60 * 1000  # 1 minute per chunk

def chunk_audio(file_path):
    """Split audio into 1-minute chunks using pydub."""
    audio = AudioSegment.from_file(file_path)
    chunks = []
    for i in range(0, len(audio), CHUNK_DURATION_MS):
        chunk = audio[i:i+CHUNK_DURATION_MS]
        chunk_path = f"{file_path}_chunk_{i//CHUNK_DURATION_MS}.wav"
        chunk.export(chunk_path, format="wav")
        chunks.append(chunk_path)
    return chunks

def transcribe_audio(file_path):
    """Transcribe audio with chunking + faster-whisper."""
    transcript = []
    chunks = chunk_audio(file_path)

    for chunk_file in chunks:
        segments, _ = model.transcribe(chunk_file)
        for segment in segments:
            transcript.append(segment.text.strip())
        os.remove(chunk_file)  # cleanup

    return " ".join(transcript)
