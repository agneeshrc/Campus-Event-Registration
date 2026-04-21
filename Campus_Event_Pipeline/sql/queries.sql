-- Total registrations per event
SELECT event_name, COUNT(*) AS total_registrations
FROM registrations
GROUP BY event_name
ORDER BY total_registrations DESC;

-- Registrations per department
SELECT department, COUNT(*) AS total
FROM registrations
GROUP BY department
ORDER BY total DESC;

-- Daily registrations
SELECT date, COUNT(*) AS total
FROM registrations
GROUP BY date
ORDER BY date;