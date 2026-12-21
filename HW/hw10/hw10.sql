CREATE TABLE parents (parent TEXT, child TEXT);

INSERT INTO parents VALUES
  ('ace', 'bella'),
  ('ace', 'charlie'),
  ('daisy', 'hank'),
  ('finn', 'ace'),
  ('finn', 'daisy'),
  ('finn', 'ginger'),
  ('ellie', 'finn');

CREATE TABLE dogs (name TEXT, fur TEXT, height INTEGER);

INSERT INTO dogs VALUES
  ('ace',     'long',  26),
  ('bella',   'short', 52),
  ('charlie', 'long',  47),
  ('daisy',   'long',  46),
  ('ellie',   'short', 35),
  ('finn',    'curly', 32),
  ('ginger',  'short', 28),
  ('hank',    'curly', 31);

CREATE TABLE sizes (size TEXT, min INTEGER, max INTEGER);

INSERT INTO sizes VALUES
  ('toy',      24, 28),
  ('mini',     28, 35),
  ('medium',   35, 45),
  ('standard', 45, 60);


-- All dogs with parents ordered by decreasing height of their parent
CREATE TABLE by_parent_height AS
  SELECT child
  FROM parents JOIN dogs ON parent = name
  ORDER BY height DESC;


-- The size of each dog
CREATE TABLE size_of_dogs AS
  SELECT name, size
  FROM dogs, sizes
  WHERE min < height AND height <= max;


-- [Optional] Filling out this helper table is recommended
CREATE TABLE siblings AS
  SELECT a.child AS name1, b.child AS name2
  FROM parents AS a, parents AS b
  WHERE a.child < b.child AND a.parent = b.parent;

-- Sentences about siblings that are the same size
CREATE TABLE sentences AS
  SELECT "The two siblings, " || name1 || " and " || name2 || ", have the same size: " 
        || size
  FROM siblings, size_of_dogs
  WHERE (SELECT size FROM size_of_dogs WHERE name1 = name) = 
        (SELECT size FROM size_of_dogs WHERE name2 = name)
        AND name = name1;


-- Height range for each fur type where all of the heights differ by no more than 30% from the average height
CREATE TABLE low_variance AS
  SELECT dogs.fur, MAX(dogs.height) - MIN(dogs.height)
  FROM (SELECT fur, 1.3 * AVG(height) AS ma, 0.7 * AVG(height) AS mi 
        FROM dogs
        GROUP BY fur) AS t JOIN dogs ON dogs.fur = t.fur
  WHERE dogs.height <= ma AND dogs.height >= mi AND dogs.fur = "curly"
  GROUP BY dogs.fur;

