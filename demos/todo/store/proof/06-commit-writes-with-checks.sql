-- One commit on one reserved connection: the checks, then the writes, all or none. Every parameter carries its type
-- (text), or XTDB refuses the statement (xtdb.pgwire/missing-arg-types); each statement numbers its own parameters.
-- The position (Order 1) and the await token of the commit are read on the same connection after COMMIT.
BEGIN READ WRITE;
ASSERT NOT EXISTS (SELECT 1 FROM <table> WHERE _id = $1), 'check:0';
INSERT INTO <table> RECORDS {_id: $1, list: $2, state: $3, note: NULL};
DELETE FROM <table> WHERE _id = $1;
COMMIT;
SHOW LATEST_SUBMITTED_TX;
