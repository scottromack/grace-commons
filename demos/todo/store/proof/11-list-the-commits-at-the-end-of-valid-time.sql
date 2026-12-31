-- List the commits at the end of valid time (XTDB 2.2.1). XTDB keeps its own list of commits in the table xt.txs, a row
-- a commit, whose valid time starts at the commit's system time. So a query whose clock stands behind that time misses
-- the row, as it misses a record (09). It showed on 2026-12-30, on a loaded machine: one connection listed three commits
-- and, a moment later, no longer did. The first list below is asked with a clock of 2020, before every commit; the
-- second with the same clock, at the end of valid time.
SETTING CLOCK_TIME = TIMESTAMP '2020-01-01T00:00:00Z' SELECT _id FROM xt.txs WHERE committed = true ORDER BY _id;
SETTING CLOCK_TIME = TIMESTAMP '2020-01-01T00:00:00Z' SELECT _id FROM xt.txs FOR VALID_TIME AS OF TIMESTAMP '9999-12-31T23:59:59Z' WHERE committed = true ORDER BY _id;
