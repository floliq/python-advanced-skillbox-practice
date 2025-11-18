SELECT s.group_id, Count(s.group_id)  FROM students s
GROUP BY s.group_id

SELECT s.group_id, ROUND(AVG(ag.grade), 2) FROM students s
JOIN assignments_grades ag ON ag.student_id  = s.student_id
GROUP BY s.group_id

SELECT s.group_id, COUNT(s.student_id)
FROM students s
LEFT JOIN assignments_grades ag ON s.student_id = ag.student_id
WHERE ag.student_id IS NULL
GROUP BY s.group_id

SELECT sg.group_id, COUNT(ag.student_id)
FROM students_groups sg
JOIN assignments a ON a.group_id = sg.group_id
JOIN assignments_grades ag ON ag.assisgnment_id = a.assisgnment_id
WHERE ag.date > a.due_date
GROUP BY sg.group_id

SELECT s.group_id, COUNT(DISTINCT s.student_id) AS students_count FROM students s
WHERE s.student_id IN (
	SELECT ag.student_id FROM assignments_grades ag
	GROUP BY ag.student_id
	HAVING count(1) > 1
)
GROUP BY s.group_id


