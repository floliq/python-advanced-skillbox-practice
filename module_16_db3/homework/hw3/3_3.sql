SELECT maker AS Maker
FROM Product LEFT JOIN PC
ON Product.model = PC.model
WHERE PC.speed >= 450
GROUP BY Maker
