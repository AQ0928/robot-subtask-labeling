SELECT * FROM segments LIMIT 5;

SELECT episode, label, ROUND(seconds, 2) AS seconds
FROM segments
WHERE label = 'grasp' AND seconds > 0.6
ORDER BY seconds DESC;

SELECT episode, label, ROUND(seconds, 2) AS seconds
FROM segments
WHERE label = 'reach' AND seconds > 2
ORDER BY seconds DESC;

SELECT label, COUNT(*) AS count, ROUND(AVG(seconds), 2) AS mean,
       ROUND(MIN(seconds), 2) AS min, ROUND(MAX(seconds), 2) AS max
FROM segments
GROUP BY label
ORDER BY mean DESC;

SELECT episode, ROUND(SUM(seconds), 2) AS total
FROM segments
GROUP BY episode
ORDER BY total DESC
LIMIT 3;

SELECT episode, ROUND(SUM(seconds), 2) AS total
FROM segments
GROUP BY episode
ORDER BY total
LIMIT 3;