TRUNCATE TABLE stg_products;
TRUNCATE TABLE stg_users;
TRUNCATE TABLE stg_orders;

INSERT INTO stg_products(product_ID, product_name, category, brand, price)
SELECT
	product_ID,
	LOWER(product_name),
	LOWER(category),
	LOWER(brand),
	price
FROM products;

INSERT INTO stg_users(user_ID, username, flag_name,  email, flag_email, gender, created_at)
SELECT
	user_ID,
	LOWER(user_name),
	CASE WHEN user_name IS NULL THEN 'missing name' ELSE 'complete' END,
	LOWER(user_email),
	CASE WHEN user_email IS NULL THEN 'missing email' ELSE 'complete' END,
	LOWER(gender),
	created_at
FROM users;

INSERT INTO stg_orders(order_ID, user_ID, product_ID, product_name, price, flag_price, quantity, total_amount, payment_method, payment_status, order_status, created_at)
SELECT
	o.order_ID,
	o.user_ID,
	o.product_ID,
	o.product_name,
	o.price,
	CASE
		WHEN o.price = 0 THEN 'price zero'
		WHEN o.price = (p.price - 6) THEN 'price discount 6'
		WHEN o.price > p.price THEN 'overpriced'
		WHEN o.price < p.price THEN 'Underpriced'
		ELSE 'normal'
	END AS flag_price,
	o.quantity,
	o.total_amount,
	LOWER(o.payment_method),
	LOWER(o.payment_status),
	LOWER(o.order_status),
	o.created_at
FROM orders o
LEFT JOIN products p ON o.product_ID = p.product_ID;
