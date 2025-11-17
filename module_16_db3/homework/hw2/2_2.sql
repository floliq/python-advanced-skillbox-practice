SELECT c.full_name date FROM 'customer' c
LEFT JOIN 'order' o ON c.customer_id = o.customer_id
WHERE o.customer_id is NULL