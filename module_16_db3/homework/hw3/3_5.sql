SELECT DISTINCT battle
FROM outcomes
WHERE ship IN (SELECT name FROM ships s JOIN classes c ON s.class = c.class WHERE c.class = 'kongo')
