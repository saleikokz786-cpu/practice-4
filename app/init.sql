CREATE TABLE IF NOT EXISTS items (id SERIAL PRIMARY KEY, name TEXT NOT NULL);
INSERT INTO items (name) SELECT x FROM (VALUES ('apple'),('banana'),('cherry')) AS t(x)
WHERE NOT EXISTS (SELECT 1 FROM items);
