-- Analytical SQL queries for Internal IT Support Ticket System

-- 1. View all tickets with related department, system, employee, and IT specialist
SELECT
    t.ticket_id,
    t.title,
    t.status,
    t.priority,
    d.department_name,
    s.system_name,
    e.full_name AS created_by,
    i.full_name AS assigned_to,
    t.created_at,
    t.resolved_at
FROM tickets t
JOIN departments d ON t.department_id = d.department_id
JOIN systems s ON t.system_id = s.system_id
JOIN employees e ON t.employee_id = e.employee_id
LEFT JOIN it_staff i ON t.assigned_to = i.it_staff_id
ORDER BY t.created_at DESC;


-- 2. Count tickets by status
SELECT
    status,
    COUNT(*) AS total_tickets
FROM tickets
GROUP BY status
ORDER BY total_tickets DESC;


-- 3. Count tickets by priority
SELECT
    priority,
    COUNT(*) AS total_tickets
FROM tickets
GROUP BY priority
ORDER BY
    CASE priority
        WHEN 'Critical' THEN 1
        WHEN 'High' THEN 2
        WHEN 'Medium' THEN 3
        WHEN 'Low' THEN 4
    END;


-- 4. Count tickets by system
SELECT
    s.system_name,
    COUNT(t.ticket_id) AS total_tickets
FROM tickets t
JOIN systems s ON t.system_id = s.system_id
GROUP BY s.system_name
ORDER BY total_tickets DESC;


-- 5. Count tickets by department
SELECT
    d.department_name,
    COUNT(t.ticket_id) AS total_tickets
FROM tickets t
JOIN departments d ON t.department_id = d.department_id
GROUP BY d.department_name
ORDER BY total_tickets DESC;


-- 6. Open and active tickets
SELECT
    t.ticket_id,
    t.title,
    t.status,
    t.priority,
    d.department_name,
    s.system_name,
    t.created_at
FROM tickets t
JOIN departments d ON t.department_id = d.department_id
JOIN systems s ON t.system_id = s.system_id
WHERE t.status IN ('Open', 'In Progress')
ORDER BY
    CASE t.priority
        WHEN 'Critical' THEN 1
        WHEN 'High' THEN 2
        WHEN 'Medium' THEN 3
        WHEN 'Low' THEN 4
    END,
    t.created_at ASC;


-- 7. Critical tickets
SELECT
    t.ticket_id,
    t.title,
    t.status,
    d.department_name,
    s.system_name,
    t.created_at
FROM tickets t
JOIN departments d ON t.department_id = d.department_id
JOIN systems s ON t.system_id = s.system_id
WHERE t.priority = 'Critical'
ORDER BY t.created_at DESC;


-- 8. Average resolution time in hours
SELECT
    ROUND(AVG(EXTRACT(EPOCH FROM (resolved_at - created_at)) / 3600), 2) AS avg_resolution_hours
FROM tickets
WHERE resolved_at IS NOT NULL;


-- 9. Average resolution time by system
SELECT
    s.system_name,
    ROUND(AVG(EXTRACT(EPOCH FROM (t.resolved_at - t.created_at)) / 3600), 2) AS avg_resolution_hours
FROM tickets t
JOIN systems s ON t.system_id = s.system_id
WHERE t.resolved_at IS NOT NULL
GROUP BY s.system_name
ORDER BY avg_resolution_hours DESC;


-- 10. IT specialist workload
SELECT
    i.full_name AS it_specialist,
    COUNT(t.ticket_id) AS assigned_tickets
FROM tickets t
JOIN it_staff i ON t.assigned_to = i.it_staff_id
GROUP BY i.full_name
ORDER BY assigned_tickets DESC;


-- 11. Tickets created per day
SELECT
    DATE(created_at) AS ticket_date,
    COUNT(*) AS total_tickets
FROM tickets
GROUP BY DATE(created_at)
ORDER BY ticket_date;


-- 12. Ticket comments with ticket titles
SELECT
    c.comment_id,
    t.title,
    c.author_name,
    c.comment_text,
    c.created_at
FROM ticket_comments c
JOIN tickets t ON c.ticket_id = t.ticket_id
ORDER BY c.created_at DESC;