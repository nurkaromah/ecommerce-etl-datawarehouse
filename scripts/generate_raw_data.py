import random
import pandas as pd
from datetime import datetime, timedelta
from sqlalchemy import create_engine

engine = create_engine("mysql+mysqlconnector://root:@127.0.0.1/E_commerce_Data_Warehouse")

# Generate product data
def product_data():
	product_info = {
		"Mouse": {"category": "Acc", "brand": "Robot"},
		"Keyboard": {"category": "Acc", "brand": "Logitech"},
		"Adaptor": {"category": "Spl", "brand": "Asus"},
		"Monitor": {"category": "Spl", "brand": "Lenovo"},
		"Speaker": {"category": "Acc", "brand": "Heatz"},
		"Fan Processor": {"category": "Imp", "brand": "Brushless Motor"},
		"SSD": {"category": "Spl", "brand": "V-Gen"}
	}

	price_info = {
		"Mouse": 75000,
		"Keyboard": 325000,
		"Adaptor": 215000,
		"Monitor": 1650000,
		"Speaker": 80000,
		"Fan Processor": 135000,
		"SSD": 759000
	}

	cost_info = {
		"Mouse": 56000,
		"Keyboard": 299000,
		"Adaptor": 189000,
		"Monitor": 1490000,
		"Speaker": 69000,
		"Fan Processor": 95000,
		"SSD": 730000
	}


	data = []

	print("Generating 7 products data...")

	for i in range(7):
		p_name = list(product_info.keys())[i]

		info = product_info[p_name]
		cat = info["category"]
		brd = info["brand"]

		price = price_info[p_name]

		cost = cost_info[p_name]

		data.append({
			"product_ID": i + 1,
			"product_name": p_name,
			"category": cat,
			"brand": brd,
			"price": price,
			"cost": cost
		})

	return data

# Generate user data
def user_data():

	print("Generating 350 user data...")
	name_gender = {
		"F": ["Ani", "Beca", "Cika", "Diva", "Ela", "Farah", "Gina"],
		"M": ["Hapid", "Iwan", "Jamal", "Karim", "Lukman", "Mufid", "Nirwana"]
	}

	data = []

	for i in range(350):
		gender = random.choice(list(name_gender.keys()))
		list_name = name_gender[gender]
		name = random.choice(list_name)
		if random.random() < 0.1:
			name = None
		if name is not None:
			email = name.lower().replace(" ", "") + "@gmail.com"
		else:
			email = None

		random_days = random.randrange((datetime(2026, 12, 31) - datetime(2018, 1, 1)).days)
		created_at = (datetime(2018, 1, 1) + timedelta(days=random_days)).strftime("%Y-%m-%d %H:%M:%S")

		data.append({
			"user_ID": i + 1,
			"user_name": name,
			"user_email": email,
			"gender": gender,
			"created_at": created_at
		})

	return data

# Generate  data orders
def order_data(df_products, df_users):

	print("Generating 1000 data...")

	payment_method = ["Transfer Bank", "QRIS", "E-Wallet", "Credit Card", "COD"]

	payment_status = ["Paid", "Unpaid"]

	order_status = ["Pending", "Processing", "Shipped", "Delivered", "Cancelled", "Return"]

	data = []

	for i in range(1000):
		random_user = df_users.sample(n=1).iloc[0]
		user = random_user["user_ID"]

		random_product = df_products.sample(n=1).iloc[0]
		product_id = random_product["product_ID"]
		price = random_product["price"]
		if random.random() < 0.05:
			price = price * 3
		elif random.random() < 0.1:
			price = 0
		elif random.random() < 0.3:
			price = price - 1000000

		quantity = random.randint(1, 5)
		total_amount = price * quantity

		p_method = random.choice(payment_method)
		p_status = random.choice(payment_status)
		o_status = random.choice(order_status)

		random_days = random.randrange((datetime(2026,12,31) - datetime(2018, 6, 30)).days)
		random_date = (datetime(2018, 6, 30) + timedelta(days=random_days)).strftime("%Y-%m-%d %H:%M:%S")

		data.append({
			"order_ID": i +1,
			"user_ID": user,
			"product_ID": product_id,
			"price": price,
			"quantity": quantity,
			"total_amount": total_amount,
			"payment_status": p_status,
			"payment_method": p_method,
			"order_status": o_status
		})

	return data


list_p = product_data()
df_p = pd.DataFrame(list_p)

list_u = user_data()
df_u = pd.DataFrame(list_u)

list_o = order_data(df_p, df_u)
df_o = pd.DataFrame(list_o)



try:
	print("Uploading data to MySQL...")

	df_p.to_sql('products', con=engine, if_exists='replace', index=False)
	print("products table uploaded successfully.")

	df_u.to_sql('users', con=engine, if_exists='replace', index=False)
	print("users table uploaded successfully.")

	df_o.to_sql('orders', con=engine, if_exists='replace', index=False)
	print("orders table uploaded successfully.")

	print("Finished All records have been loaded into the database")

except Exception as e:
	print(f"Error: Failed to upload data! Details: {e}")
