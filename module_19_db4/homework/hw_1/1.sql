SELECT t.full_name as teacher_name, ROUND(AVG(ag.grade), 2) as average_grade from teachers t
	JOIN assignments a ON a.teacher_id = t.teacher_id
	JOIN assignments_grades ag ON a.assisgnment_id = ag.assisgnment_id
	GROUP BY ag.assisgnment_id
	ORDER BY average_grade ASC
	LIMIT 1
