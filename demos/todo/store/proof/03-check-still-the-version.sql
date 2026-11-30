-- In the write transaction: the record is still the version read. Fails, and refuses the whole transaction, once
-- another commit wrote the record or took it out.
ASSERT EXISTS (SELECT 1 FROM <table> WHERE _id = $1 AND CAST(_system_from AS VARCHAR) = $2), 'check:0';
