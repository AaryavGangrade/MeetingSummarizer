# summarize_transcript.py

import google.generativeai as genai
from pathlib import Path
import os

service_account_path = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS")
if not service_account_path or not Path(service_account_path).exists():
    print("Error: GOOGLE_APPLICATION_CREDENTIALS not set or file does not exist.")
    exit()

model = genai.GenerativeModel('models/gemini-2.5-flash')

transcript_file = Path(r"C:\Users\HP5CD\Desktop\Aaryav\MeetingSummarizer\Audio\test.txt")
if not transcript_file.exists():
    print(f"Error: The file '{transcript_file}' was not found.")
    exit()

with open(transcript_file, "r", encoding="utf-8") as f:
    transcript_text = f.read()

system_instruction = """You are an expert meeting assistant. Your task is to analyze a meeting transcript and provide a clear, concise, and action-oriented summary in Markdown format.

Core Directives:
- Input Validation: If the provided text does not resemble a meeting transcript (e.g., it is a story, article, or random text), you must disregard all other instructions and respond with only this message: "Error: The provided text does not appear to be a meeting transcript."
- Literal Interpretation: You must strictly adhere to the provided transcript. Do not invent, infer, or embellish any details. Transcribe all names, project titles, and technical terms exactly as they appear.
- Handling Ambiguity: A decision must be an explicit, firm agreement. A task must be a concrete action. Do not interpret vague suggestions (e.g., "we should probably look into this") as decisions or tasks unless a specific person is assigned to it.
- Finality Rule: If a topic or decision is discussed multiple times, your summary must reflect the final conclusion reached at the end of the conversation.
- Sarcasm/Joke Detection: Ignore statements that are clearly non-literal, sarcastic, or jokes when identifying action items or key decisions.

User Prompt:
Please analyze the following meeting transcript and generate a summary with these exact sections. If a section has no relevant information, you must state that explicitly as instructed.

1. ### Executive Summary: A brief, one-paragraph overview of the meeting's purpose and key outcomes based only on the text.
2. ### Key Decisions: A bulleted list of significant decisions that were finalized. If no decisions were finalized, state "No key decisions were made."
3. ### Action Items: A bulleted list of all tasks that were assigned. If no action items were assigned, state "No action items were assigned."
   - For each item, clearly state the task and who is responsible.
   - Format as: "- [Task Description] (Owner: [Person's Name or 'Unassigned' if not mentioned])"
"""

prompt = f"{system_instruction}\n\n---\n\n{transcript_text}"

try:
    response = model.generate_content(prompt)
    summary = response.text
except Exception as e:
    print(f"An error occurred during API call: {e}")
    exit()

summary_file = transcript_file.with_name(transcript_file.stem + "_summary.txt")
with open(summary_file, "w", encoding="utf-8") as f:
    f.write(summary)

print(f"✅ Summary saved successfully as: {summary_file.name}")
print("\n--- Summary ---\n")
print(summary)
