-- In the write transaction: the set read (every record matching the filter) is still the set read: as many records,
-- and none that is not one of the members at its version. Catches a record joining, leaving or rewritten in place.
ASSERT (SELECT COUNT(*) FROM <table> WHERE list = $1) = 2
   AND NOT EXISTS (SELECT 1 FROM <table> WHERE list = $1
                   AND NOT ((_id = $2 AND CAST(_system_from AS VARCHAR) = $3) OR (_id = $4 AND CAST(_system_from AS VARCHAR) = $5))),
   'check:0';
