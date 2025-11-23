import os
from fpdf import FPDF
from docx import Document
from datetime import datetime

def generate_pdf(filename, aligned_transcript, summary, meeting_title="Meeting"):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, meeting_title, ln=True)
    pdf.set_font("Arial", '', 12)
    pdf.cell(0, 8, f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}", ln=True)
    pdf.ln(5)
    
    # Summary
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 8, "Summary", ln=True)
    pdf.set_font("Arial", '', 12)
    if isinstance(summary, dict):  # GPT summary
        for key in ["short", "medium", "detailed"]:
            pdf.multi_cell(0, 6, f"{key.capitalize()} Summary: {summary.get(key, '')}")
            pdf.ln(2)
        pdf.multi_cell(0, 6, "Action Items:")
        for item in summary.get("action_items", []):
            pdf.multi_cell(0, 6, f"{item['speaker']} → {item['task']}")
    else:  # BART summary
        pdf.multi_cell(0, 6, summary.get("summary", ""))
    pdf.ln(5)
    
    # Transcript
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(0, 8, "Transcript", ln=True)
    pdf.set_font("Arial", '', 12)
    for seg in aligned_transcript:
        pdf.multi_cell(0, 6, f"[{seg['speaker']}] {seg['text']}")
    
    pdf.output(filename)
    return filename

def generate_docx(filename, aligned_transcript, summary, meeting_title="Meeting"):
    doc = Document()
    doc.add_heading(meeting_title, 0)
    doc.add_paragraph(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    doc.add_paragraph()
    
    # Summary
    doc.add_heading("Summary", level=1)
    if isinstance(summary, dict):
        for key in ["short", "medium", "detailed"]:
            doc.add_heading(f"{key.capitalize()} Summary", level=2)
            doc.add_paragraph(summary.get(key, ''))
        doc.add_heading("Action Items", level=2)
        for item in summary.get("action_items", []):
            doc.add_paragraph(f"{item['speaker']} → {item['task']}")
    else:
        doc.add_paragraph(summary.get("summary", ""))
    
    # Transcript
    doc.add_heading("Transcript", level=1)
    for seg in aligned_transcript:
        doc.add_paragraph(f"[{seg['speaker']}] {seg['text']}")
    
    doc.save(filename)
    return filename

def generate_md(filename, aligned_transcript, summary, meeting_title="Meeting"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"# {meeting_title}\n")
        f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n")
        
        f.write("## Summary\n")
        if isinstance(summary, dict):
            for key in ["short", "medium", "detailed"]:
                f.write(f"### {key.capitalize()} Summary\n")
                f.write(f"{summary.get(key,'')}\n\n")
            f.write("### Action Items\n")
            for item in summary.get("action_items", []):
                f.write(f"- {item['speaker']} → {item['task']}\n")
        else:
            f.write(f"{summary.get('summary','')}\n\n")
        
        f.write("## Transcript\n")
        for seg in aligned_transcript:
            f.write(f"- [{seg['speaker']}] {seg['text']}\n")
    
    return filename
