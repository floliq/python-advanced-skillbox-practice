SELECT full_name FROM students s WHERE s.group_id IN (
	SELECT group_id FROM students_groups sg2 WHERE teacher_id = (
		SELECT a.teacher_id FROM assignments_grades ag
		JOIN assignments a ON a.assisgnment_id = ag.assisgnment_id
		GROUP BY a.assisgnment_id
		ORDER BY AVG(ag.grade) DESC
		LIMIT 1
	)
)
