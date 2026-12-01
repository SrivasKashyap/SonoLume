import warnings
import serial
import mss
import soundcard as sc
import numpy as np
import time

warnings.filterwarnings("ignore", category=sc.SoundcardRuntimeWarning)

s = serial.Serial('COM10', 115200, timeout=0)
time.sleep(2)
mc = sc.get_microphone(id=str(sc.default_speaker().name), include_loopback=True)
p = 0.05

with mss.MSS() as sct, mc.recorder(samplerate=44100, blocksize=2048) as rec:
    m = sct.monitors[1]
    while True:
        d = rec.record(numframes=2048)[:, 0]
        v = float(np.sqrt(np.mean(d ** 2)))
        p = max(v, p * 0.96, 0.01)
        br = ((v / p) ** 1.5) if v > 0.002 else 0.0
        br = float(np.clip(br, 0.0, 1.0))

        img = np.array(sct.grab(m))[::16, ::16]
        b = float(np.mean(img[:, :, 0]))
        g = float(np.mean(img[:, :, 1]))
        r = float(np.mean(img[:, :, 2]))

        mn = min(r, g, b) * 0.75
        r = max(0.0, r - mn)
        g = max(0.0, g - mn)
        b = max(0.0, b - mn)

        mx = max(r, g, b, 1.0)
        r = int(np.clip((r / mx) * br * 255, 0, 255))
        g = int(np.clip((g / mx) * br * 255, 0, 255))
        b = int(np.clip((b / mx) * br * 255, 0, 255))

        s.write(f"{r},{g},{b}\n".encode())