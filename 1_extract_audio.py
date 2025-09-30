import os
from pydub import AudioSegment

SAMPLE_RATE = 16000
CHANNELS = 1
SAMPLE_WIDTH = 2
INPUT_VIDEO_FILE = "downloaded_video.mp4"
OUTPUT_AUDIO_FILE = "output/audio.wav"

def extract_audio():
    if not os.path.exists("output"):
        os.makedirs("output")
        
    print("Extracting audio...")
    video = AudioSegment.from_file(INPUT_VIDEO_FILE)
    audio = video.set_channels(CHANNELS).set_frame_rate(SAMPLE_RATE).set_sample_width(SAMPLE_WIDTH)
    audio.export(OUTPUT_AUDIO_FILE, format="wav")
    print(f"Audio extracted and saved to {OUTPUT_AUDIO_FILE}")

if __name__ == "__main__":
    extract_audio()