-- In the write transaction: there is still no record with this key.
ASSERT NOT EXISTS (SELECT 1 FROM <table> WHERE _id = $1), 'check:0';
