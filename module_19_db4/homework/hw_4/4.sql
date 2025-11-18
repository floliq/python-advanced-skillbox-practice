SELECT MIN(expired) as minimun, ROUND(AVG(expired), 2) as avarage, MAX(expired) as maximum FROM (
	SELECT sg.group_id, COUNT(ag.assisgnment_id) as expired FROM students_groups sg
	JOIN assignments a ON a.group_id = sg.group_id
	JOIN assignments_grades ag ON  a.assisgnment_id = ag.assisgnment_id
	WHERE ag.date > a.due_date
	GROUP BY sg.group_id
)
