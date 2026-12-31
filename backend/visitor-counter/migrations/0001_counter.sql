-- Aggregates are never deleted by session cleanup or annual rollover.
CREATE TABLE annual_counts (year INTEGER PRIMARY KEY, visits INTEGER NOT NULL DEFAULT 0 CHECK(visits >= 0));
CREATE TABLE counter_metadata (id INTEGER PRIMARY KEY CHECK(id = 1), started_at INTEGER NOT NULL);
CREATE TABLE sessions (token_hash TEXT PRIMARY KEY, year INTEGER NOT NULL, expires_at INTEGER NOT NULL);
CREATE INDEX sessions_expiry ON sessions(expires_at);
CREATE TRIGGER count_new_session AFTER INSERT ON sessions BEGIN
  INSERT INTO annual_counts(year, visits) VALUES(NEW.year, 1)
  ON CONFLICT(year) DO UPDATE SET visits = visits + 1;
END;
