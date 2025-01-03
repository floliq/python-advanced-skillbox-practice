SELECT o.order_no, c.full_name, m.full_name FROM 'order' o
INNER JOIN 'customer' c ON c.customer_id = o.customer_id
INNER JOIN 'manager' m ON m.manager_id = o.manager_id
WHERE c.city != m.city;
