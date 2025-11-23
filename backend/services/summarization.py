from transformers import pipeline

# Initialize the summarizer once (using BART)
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def summarize_transcript(transcript):
    """
    Summarizes transcript input.
    - transcript can be a plain string
    - or a list of diarization segments (dicts with 'speaker' and 'text')
    """

    # If transcript is a list of dicts, extract the text
    if isinstance(transcript, list):
        transcript_text = " ".join([seg["text"] for seg in transcript if "text" in seg])
    else:
        transcript_text = str(transcript)

    # Split into chunks (because models have input length limits)
    max_chunk = 1000
    chunks = [transcript_text[i:i+max_chunk] for i in range(0, len(transcript_text), max_chunk)]

    summaries = []
    for chunk in chunks:
        if chunk.strip():  # skip empty chunks
            summary = summarizer(chunk, max_length=150, min_length=40, do_sample=False)
            summaries.append(summary[0]["summary_text"])

    # Join all summaries together
    final_summary = " ".join(summaries)
    return final_summary
