CREATE TABLE IF NOT EXISTS dim_product(
	product_key INT AUTO_INCREMENT PRIMARY KEY,
	product_ID BIGINT(20),
	product_name VARCHAR(250),
	category VARCHAR(100),
	brand VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS dim_user(
	user_key INT AUTO_INCREMENT PRIMARY KEY,
	user_ID BIGINT(20),
	username VARCHAR(250),
	email VARCHAR(250),
	gender VARCHAR(250),
	created_at DATETIME
);

CREATE TABLE IF NOT EXISTS fact_order(
	order_key INT AUTO_INCREMENT PRIMARY KEY,
	order_ID BIGINT(20),
	user_key BIGINT(20),
	product_key BIGINT(20),
	price DECIMAL(12, 2),
	quantity BIGINT(20),
	total_amount DECIMAL(12, 2),
	payment_method VARCHAR(250),
	payment_status VARCHAR(250),
	order_status VARCHAR(250),
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
