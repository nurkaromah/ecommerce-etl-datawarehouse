import pandas as pd
import random
from datetime import datetime, timedelta
from database import engine


def user_data():

	gender_name = {
		"F" : ["Ani", "Bunga", "Cika", "Diva", "Ela", "Gina"],
		"M" : ["Hafiz", "Irwan", "Jamal", "Karim", "Lukman", "Mufid"]
	}

	data = []

	for i in range(30):
		gender = random.choice(list(gender_name.keys()))
		list_name = gender_name[gender]
		name = random.choice(list_name)
		email = None

		if random.random() < 0.1:
			name = None
		if name is not None:
			email = name.lower().replace(" ", "") + "@gmail.com"

		random_days = random.randrange((datetime(2026, 12, 31) - datetime(2018, 8, 10)).days)
		created_at = (datetime(2018, 8, 10) + timedelta(days=random_days)).strftime("%Y-%m-%d %H-%M-%S")


		data.append({
			"user_ID" : i + 1,
			"user_name" : name,
			"gender" : gender,
			"user_email" : email,
			"created_at" : created_at
		})

	return data

list_u = user_data()
df_u = pd.DataFrame(list_u)

