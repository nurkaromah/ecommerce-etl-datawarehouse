import sys
import os
import pandas as pd
from pathlib import Path
from sqlalchemy import text


BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

try:
	from data.raw.database import engine
# from sqlalchemy import text

except ImportError:
	print("Gagar import engine")
	sys.exit(1)


OUTPUT_DIR = BASE_DIR / "data" / "process"

sql_files = [
	'01_stg_schema.sql',
	'02_dw_schema.sql',
	'03_transform_stg.sql',
	'04_transform_dw.sql'
]


def run_transformation():
	try:
		with engine.begin() as conn:
			for file_name in sql_files:
				path_to_file = BASE_DIR / "sql" / file_name

				if path_to_file .exists():
					print(f"Executing: {file_name}.....")
					query = path_to_file.read_text()

					for command in query.split(';'):
						if command.strip():
							conn.execute(text(command))

				else:
					print(f"there is not file in {path_tofile}")

		print("\nAll procceses succesfully")

	except Exception as e:
		print(f"Error: {e}")

def export_to_csv():
	print("\n--- Export Output to CSV ---")
	OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

	tables = ['dim_user', 'dim_product', 'fact_order']

	with engine.connect() as conn:
		for table in tables:
			df = pd.read_sql(text(f"SELECT * FROM {table}"), conn)
			for col in df.select_dtypes(include=['object', 'string']).columns:
				df[col] = df[col].str.lower()

			file_path = OUTPUT_DIR / f"{table}.csv"
			df.to_csv(file_path, index=False)
			print(f"Exported: {file_path}")




if __name__== "__main__":
	run_transformation()
	export_to_csv()
