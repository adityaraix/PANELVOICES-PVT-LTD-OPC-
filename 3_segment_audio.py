import os
import json
from pydub import AudioSegment

INPUT_AUDIO_FILE = "output/audio.wav"
INPUT_TIMESTAMPS_FILE = "output/timestamps.json"
OUTPUT_CLIPS_FOLDER = "output/clips"

def export_segments():
    if not os.path.exists(OUTPUT_CLIPS_FOLDER):
        os.makedirs(OUTPUT_CLIPS_FOLDER)
        
    print("Exporting audio segments...")
    
    with open(INPUT_TIMESTAMPS_FILE, "r") as f:
        segments = json.load(f)
        
    audio = AudioSegment.from_wav(INPUT_AUDIO_FILE)
    
    for i, segment in enumerate(segments):
        start_time_ms = int(segment["start"] * 1000)
        end_time_ms = int(segment["end"] * 1000)
        
        clip = audio[start_time_ms:end_time_ms]
        filename = f"segment_{i+1:02d}.wav"
        output_path = os.path.join(OUTPUT_CLIPS_FOLDER, filename)
        
        clip.export(output_path, format="wav")
        print(f"Exported {filename} from {segment['start']:.2f}s to {segment['end']:.2f}s")
    
    print("\nProcessing complete! All deliverables are in the 'output' folder.")

if __name__ == "__main__":
    export_segments()