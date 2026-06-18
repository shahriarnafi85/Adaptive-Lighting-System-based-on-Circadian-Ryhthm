#!/usr/bin/env python3
"""
File	: melatonin_logger.py
Project : FYDP Group 15 — Circadian Adaptive Lighting System
Semester: FYDP-C (Spring 2026)
Purpose : Background logging process. Reads circadian data
      	every 30 seconds and appends a row to a CSV file
      	for trend analysis and report data collection.
Run 	: python3 ~/Downloads/melatonin_logger.py
"""
 
import json, csv, os, time
from datetime import datetime
 
LOG_FILE  = "/home/fydp-c-15/Downloads/melatonin_log.csv"
DATA_FILE = "/tmp/circadian_data.json"
 
 
def log_reading():
	"""Read current state and append one row to the CSV log."""
	try:
    	with open(DATA_FILE) as f:
        	data = json.load(f)
 
    	row = {
            "timestamp":       data.get("timestamp", datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
            "suppression":     data.get("suppression",     0),
            "cct":             data.get("cct",             "---"),
            "illuminance":     data.get("illuminance",     0),
            "hr":              data.get("hr",              0),
            "spo2":            data.get("spo2",            0),
            "temp":            data.get("temp",            0),
            "state":           data.get("state",           "---"),
            "alertness_score": data.get("alertness_score", 0),
    	}
 
    	file_exists = os.path.exists(LOG_FILE)
    	with open(LOG_FILE, "a", newline="") as f:
        	writer = csv.DictWriter(f, fieldnames=row.keys())
        	if not file_exists:
                writer.writeheader()
            writer.writerow(row)
 
    	print(f"[LOG] {row['timestamp']}  |  "
              f"Suppression: {row['suppression']:.0f}%  |  "
          	f"CCT: {row['cct']}  |  "
              f"Alertness: {row['alertness_score']:.0f}/100")
 
	except Exception as e:
    	print(f"[LOG ERROR] {e}")
 
 
print("=" * 50)
print("  MELATONIN LOGGER — FYDP Group 15")
print("=" * 50)
print(f"  Log file : {LOG_FILE}")
print("  Interval : every 30 seconds")
print("  Ctrl+C to stop\n")
 
try:
	while True:
    	log_reading()
    	time.sleep(30)
except KeyboardInterrupt:
	print(f"\nLogger stopped. Data saved to:\n{LOG_FILE}")



