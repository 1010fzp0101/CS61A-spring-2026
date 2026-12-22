CREATE table newest AS
  SELECT title, year 
  FROM titles
  ORDER BY year DESC
  LIMIT 10;


CREATE table dog_movies AS 
  SELECT title, character
  FROM titles JOIN principals ON titles.tconst = principals.tconst
  WHERE character LIKE "%dog%";


CREATE table leads AS 
  SELECT name, count(*)
  FROM principals JOIN names ON principals.nconst = names.nconst
  WHERE ordering = 1
  GROUP BY names.nconst
  HAVING count(*) > 10;


CREATE table long_movies AS 
  SELECT decade, COUNT(*) AS count
  FROM (SELECT (year / 10 * 10) || 's' AS decade
        FROM titles
        WHERE runtime > 180)
  GROUP BY decade;

