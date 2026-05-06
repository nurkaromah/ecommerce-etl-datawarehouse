import pandas as pd
from database import engine
from datetime import datetime, timedelta


def product_data():
	product_info = {
		"Mouse": {"category": "ACC", "brand": "Robot"},
		"Keyboard": {"category": "ACC", "brand": "Logitech"},
		"Adaptor": {"category": "SPL", "brand": "Asus"},
		"Monitor": {"category": "SPL", "brand": "Lenovo"},
		"Speaker": {"category": "ACC", "brand": "Heatz"},
		"Fan Processor": {"category": "IMP", "brand": "Brushless Motor"},
		"SSD": {"category": "SPL", "brand": "V-Gen"}
	}

	price_info = {
		"Mouse": 7,
		"Keyboard": 31,
		"Adaptor": 23,
		"Monitor": 210,
		"Speaker": 8,
		"Fan Processor": 27,
		"SSD" : 150
	}

	data = []


	for i in range(7):
		p_name = list(product_info.keys())[i]
		info = product_info[p_name]
		cat = info["category"]
		brd = info["brand"]
		price = price_info[p_name]

		data.append({
			"product_ID" : i + 1,
			"product_name": p_name,
			"category" : cat,
			"brand" : brd,
			"price" : price
		})
	return data

list_p = product_data()
df_p = pd.DataFrame(list_p)

