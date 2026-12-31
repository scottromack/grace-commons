-- A failed check answers SQLSTATE P0004, category conflict, code xtdb/assert-failed, its message the check's label:
-- the runner reads again and decides again. A statement that fails otherwise (a division by zero after two inserts)
-- answers 08P01, category incorrect: storage-failure. Either way xt.txs keeps the transaction as not committed, with
-- its error, and none of its writes is visible:
SELECT _id, committed, error FROM xt.txs FOR VALID_TIME AS OF TIMESTAMP '9999-12-31T23:59:59Z' ORDER BY _id DESC LIMIT 1;
