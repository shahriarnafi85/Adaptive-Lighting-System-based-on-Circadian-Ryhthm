# ============================================================
# run_commands.sh — FYDP Group 15
# Complete system startup and utility commands
# ============================================================
 
# ── Terminal 1: Health data receiver ─────────────────────────
python3 ~/Downloads/health_receiver.py
 
# ── Terminal 2: Main adaptive lighting system ─────────────────
sudo /home/fydp-c-15/.pyenv/versions/3.11.11/bin/python3 \
     ~/Downloads/adaptive_lighting.py
 
# ── Terminal 3: Web dashboard server ──────────────────────────
python3 ~/Downloads/dashboard.py
 
# ── Terminal 4 (optional): Melatonin data logger ──────────────
python3 ~/Downloads/melatonin_logger.py
 
# ── Browser: Open dashboard on any device on same WiFi ────────
# http://192.168.137.63:8080
 
 
# ── If GPIO is busy (kill all Python processes) ───────────────
sudo killall python3
 
 
# ── LED color verification test ───────────────────────────────
sudo /home/fydp-c-15/.pyenv/versions/3.11.11/bin/python3 -c "
import board, neopixel, time
p = neopixel.NeoPixel(board.D18, 160, brightness=0.5,
	auto_write=False, pixel_order=neopixel.GRB)
print('RED');  p.fill((255, 0, 0)); p.show(); time.sleep(3)
print('BLUE'); p.fill((0, 0, 255)); p.show(); time.sleep(3)
print('OFF');  p.fill((0, 0, 0));   p.show()
"
 
 
# ── Python package installation ───────────────────────────────
sudo /home/fydp-c-15/.pyenv/versions/3.11.11/bin/pip3 install \
	adafruit-blinka \
    adafruit-circuitpython-as7341 \
	ai-edge-litert \
	lgpio \
	pyserial \
	numpy \
	flask
 
# Voice announcement support
sudo apt install espeak -y
