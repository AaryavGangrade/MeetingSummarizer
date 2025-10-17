import whisper
from pathlib import Path
from tqdm import tqdm
import torch

audio_file = Path(r"C:\Users\HP5CD\Desktop\Aaryav\MeetingSummarizer\Audio\test.mp3")
output_file = audio_file.with_suffix(".txt")

device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Whisper will run on: {device}")

print("Loading Whisper model...")
model = whisper.load_model("small").to(device)

print("Transcribing audio, this may take a while...")
result = model.transcribe(str(audio_file))

transcript_text = ""
for segment in tqdm(result["segments"], desc="Processing segments"):
    start_min, start_sec = divmod(int(segment["start"]), 60)
    end_min, end_sec = divmod(int(segment["end"]), 60)
    timestamp = f"[{start_min:02d}:{start_sec:02d} - {end_min:02d}:{end_sec:02d}]"
    
    transcript_text += f"{timestamp} {segment['text'].strip()}\n\n"

with open(output_file, "w", encoding="utf-8") as f:
    f.write(transcript_text)

print(f"Transcript saved as: {output_file.name}")
