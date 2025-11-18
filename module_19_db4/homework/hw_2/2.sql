SELECT s.full_name, ROUND(AVG(ag.grade), 2) as avg_grade FROM students s
JOIN assignments_grades ag ON ag.student_id = s.student_id
GROUP BY s.student_id
ORDER BY avg_grade DESC
LIMIT 10
