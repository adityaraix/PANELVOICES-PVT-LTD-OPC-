import os
import json
import webrtcvad
import wave

SAMPLE_RATE = 16000
CHANNELS = 1
SAMPLE_WIDTH = 2
FRAME_DURATION_MS = 30
INPUT_AUDIO_FILE = "output/audio.wav"
OUTPUT_TIMESTAMPS_FILE = "output/timestamps.json"

def get_vad_segments(audio_path, aggressiveness=3):
    vad = webrtcvad.Vad(aggressiveness)
    
    with wave.open(audio_path, 'rb') as wf:
        audio_data = wf.readframes(wf.getnframes())

    frame_size = int(SAMPLE_RATE * FRAME_DURATION_MS / 1000)
    frames = [audio_data[i:i + frame_size * SAMPLE_WIDTH] for i in range(0, len(audio_data), frame_size * SAMPLE_WIDTH)]
    
    speech_segments = []
    current_segment_start = None

    for i, frame in enumerate(frames):
        if len(frame) != frame_size * SAMPLE_WIDTH:
            continue
        is_speech = vad.is_speech(frame, SAMPLE_RATE)
        
        if is_speech and current_segment_start is None:
            current_segment_start = i * FRAME_DURATION_MS
        elif not is_speech and current_segment_start is not None:
            speech_segments.append({"start": current_segment_start / 1000.0, "end": (i * FRAME_DURATION_MS) / 1000.0})
            current_segment_start = None

    if current_segment_start is not None:
        speech_segments.append({"start": current_segment_start / 1000.0, "end": len(audio_data) / (SAMPLE_RATE * SAMPLE_WIDTH)})

    return speech_segments

if __name__ == "__main__":
    print("Detecting speech segments...")
    speech_segments = get_vad_segments(INPUT_AUDIO_FILE, aggressiveness=3)
    
    with open(OUTPUT_TIMESTAMPS_FILE, "w") as f:
        json.dump(speech_segments, f, indent=4)
        
    print(f"Speech timestamps saved to {OUTPUT_TIMESTAMPS_FILE}")