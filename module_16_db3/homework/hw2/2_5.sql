SELECT DISTINCT c1.full_name, c2.full_name FROM 'customer' c1
INNER JOIN 'customer' c2 on c1.city = c2.city
INNER JOIN 'order' o on o.order_no = c1.customer_id
WHERE o.manager_id = (SELECT manager_id from 'order' WHERE customer_id = c2.customer_id);