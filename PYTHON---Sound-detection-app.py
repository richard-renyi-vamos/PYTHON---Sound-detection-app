import sounddevice as sd
import numpy as np
import time

# =========================
# CONFIGURATION
# =========================
SAMPLE_RATE = 44100       # Hz
DURATION = 0.2            # seconds per chunk
THRESHOLD = 0.05          # sensitivity (adjust!)
COOLDOWN = 1.5            # seconds between detections

last_trigger_time = 0


def detect_sound(indata, frames, time_info, status):
    global last_trigger_time

    volume_norm = np.linalg.norm(indata) / frames
    current_time = time.time()

    if volume_norm > THRESHOLD:
        if current_time - last_trigger_time > COOLDOWN:
            print(f"🔊 SOUND DETECTED! Volume: {volume_norm:.3f}")
            last_trigger_time = current_time


print("🎧 Listening for sound... Press CTRL+C to stop.")

with sd.InputStream(
    channels=1,
    samplerate=SAMPLE_RATE,
    callback=detect_sound,
    blocksize=int(SAMPLE_RATE * DURATION)
):
    while True:
        time.sleep(0.1)
