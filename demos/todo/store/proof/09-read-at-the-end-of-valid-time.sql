-- Read at the end of valid time (XTDB 2.2.1). The store writes no valid time, so a record's valid time starts at its
-- commit's system time; under load that time ran ahead of XTDB's clock at the next query (2026-12-01: a commit stamped
-- 42 ms after the next query's CURRENT_TIMESTAMP), so a read at the valid time now missed a fresh write and still showed a
-- fresh delete. A read at the end of valid time answers what the commits up to its snapshot wrote, and waits for nothing.
-- First $1: a record whose valid time starts an hour ahead, as the skew does by a few milliseconds; the read at now
-- misses it, the read at the end of valid time answers it. Then $2: written, then taken out by a later commit; the read
-- at the end of valid time answers nothing for it.
INSERT INTO <table> RECORDS {_id: $1, list: 'p09', state: 'open', note: NULL, _valid_from: CURRENT_TIMESTAMP + INTERVAL '1' HOUR};
SELECT _id FROM <table> WHERE _id = $1;
SELECT _id FROM <table> FOR VALID_TIME AS OF TIMESTAMP '9999-12-31T23:59:59Z' WHERE _id = $1;
INSERT INTO <table> RECORDS {_id: $1, list: 'p09', state: 'open', note: NULL};
DELETE FROM <table> WHERE _id = $1;
SELECT _id FROM <table> FOR VALID_TIME AS OF TIMESTAMP '9999-12-31T23:59:59Z' WHERE _id = $1;
