from typing import List, Dict

def align_transcript(transcript: str, diarization: List[Dict]) -> List[Dict]:
    """
    Simple alignment of transcript to speakers.
    Returns a list of {speaker, start, end, text}
    """
    import re

    # Split transcript into sentences
    sentences = re.split(r'(?<=[.?!])\s+', transcript)

    aligned = []
    segment_index = 0
    for sentence in sentences:
        if segment_index >= len(diarization):
            break

        segment = diarization[segment_index]
        aligned.append({
            "speaker": segment["speaker"],
            "start": segment["start"],
            "end": segment["end"],
            "text": sentence
        })

        # Move to next segment every few sentences (simple heuristic)
        if len(aligned) % 2 == 0:
            segment_index += 1

    return aligned
