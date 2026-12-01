cat << 'EOF' > README.md
# SonoLume

Real-time audio- and video-reactive lighting for a 12V RGB LED strip (60 LEDs) using an **Arduino Uno**, **Adafruit Motor Shield**, and a host script that maps screen colors to RGB channels and audio loudness to brightness.

## Hardware Setup

* **Microcontroller & Shield:** Arduino Uno + Adafruit Motor Shield (`AFMotor` / `L293D` channels)
* **LED Strip:** 12V RGB LED strip (60 LEDs), wired to channels `M1`, `M2`, and `M3`
* **Power:** 12V external power supply connected to `EXT_PWR` with the **PWR jumper cap removed**
* **Driver Note:** Uses `setSpeed(0)` instead of `run(RELEASE)` to shut off inactive channels cleanly and avoid channel bleed or ground/brake behavior

## Wiring Notes

* **PWR Jumper Cap:** Keep the **PWR jumper cap OFF** on the motor shield when using a 12V supply for the LED strip alongside the USB serial connection.
* **External 12V Supply:** Connect the 12V power adapter to `EXT_PWR` (observing polarity) to power the 60-LED strip instead of relying on 5V USB power.
* **RGB Channels (`M1`–`M3`):** Wire the three LED color channels to `M1`, `M2`, and `M3` based on actual lit color rather than strip silkscreen labels if any strip markings are swapped.
* **Serial / USB Link:** Keep the USB cable connected between the host machine and the Arduino Uno at `115200` baud for `R,G,B\n` data transfer.

## How It Works

1. **Video Color:** Samples screen pixels in real time, removes neutral gray wash, and normalizes the dominant RGB ratios so colors stay saturated.
2. **Audio Brightness:** Computes live audio loudness (RMS) with adaptive peak tracking and a power curve so quiet passages dim down and louder beats boost brightness.
3. **Serial Output:** Streams `R,G,B\n` values over USB serial at `115200` baud to the Arduino sketch, which constrains values to `0-255` and drives `M1`-`M3`.

## Quick Start

1. Flash the Arduino sketch onto the Arduino Uno with `AFMotor.h` installed.
2. Keep the PWR jumper cap off and connect 12V power to `EXT_PWR` plus the USB cable to your host machine.
3. Run the host script pointed at your active serial port and audio/screen source, then play video and audio on your display.
EOF
