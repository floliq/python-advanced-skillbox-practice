SELECT c.full_name, m.full_name, purchase_amount, date FROM 'order'
LEFT JOIN 'customer' c ON c.customer_id = 'order'.customer_id
LEFT JOIN 'manager' m ON m.manager_id = 'order'.manager_id;