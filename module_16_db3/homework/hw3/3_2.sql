SELECT Product.model, PC.price
FROM PC INNER JOIN Product
ON PC.model = Product.model
WHERE Product.maker = 'B'
UNION
SELECT Product.model, Laptop.price
FROM Laptop INNER JOIN Product
ON Laptop.model = Product.model
WHERE Product.maker = 'B'
UNION
SELECT Product.model, Printer.price
FROM Printer INNER JOIN Product
ON Printer.model = Product.model
WHERE Product.maker = 'B'
