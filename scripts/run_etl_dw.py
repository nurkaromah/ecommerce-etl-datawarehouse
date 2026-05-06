import subprocess
import datetime
import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

PYTHON_EXEC = sys.executable

def run_job():
	print(f"\n[{datetime.datetime.now()}] === Starting Daily ETL Pipeline ===")

	os.chdir(BASE_DIR)

	try:
		print("Step 1 : Generating Raw Data...")
		subprocess.run([PYTHON_EXEC, "data/raw/main.py"], check=True)

		print("Step 2 : Running SQL Transformation...")
		subprocess.run([PYTHON_EXEC, "scripts/transform_data.py"], check=True)

		print(f"[{datetime.datetime.now()}] === ETL Job Completed Successfully! ===")

	except subprocess.CalledProcessError as e:
		print(f"Pipeline failed at step: {e}")
	except Exception as e:
		print(f"An unexpected error ocuured: {e}")

if __name__ == "__main__":
	run_job()
