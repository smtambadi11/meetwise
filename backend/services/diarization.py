import torch
from pyannote.audio import Pipeline
import os
from dotenv import load_dotenv

# Load Hugging Face token
load_dotenv()
HF_TOKEN = os.getenv("HF_TOKEN")

# Load diarization pipeline (pretrained model)
pipeline = Pipeline.from_pretrained("pyannote/speaker-diarization", use_auth_token=HF_TOKEN)

def diarize_audio(file_path: str):
    """Returns diarization segments with speaker labels"""
    diarization = pipeline(file_path)

    results = []
    for turn, _, speaker in diarization.itertracks(yield_label=True):
        segment = {
            "speaker": speaker,
            "start": turn.start,
            "end": turn.end
        }
        results.append(segment)
    
    return results
