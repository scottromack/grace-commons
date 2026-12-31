-- In the write transaction: the set read (every record matching the filter) is still the set read. A set of n members is asked in
-- parts (100 members in the store, two in this proof), every ASSERT carrying the same label: the first holds that the rows of the
-- filter are n (a record that joined, or one that left, changes the count) and that the rows of the filter which are one of the first
-- part at its version are as many as the part holds (a record that left, or was rewritten in place, is missing from its part); each
-- later part holds the second of these for its members. The members are distinct keys, so the rows are n and every member stands
-- at its version exactly where the one ASSERT that names all of them holds; XTDB 2.2.1 does not compile that one past ~160 members
-- (the parts do, at any n). The count rides in the first part's ASSERT: a statement of its own for every set made the runs of
-- store/ and app/ run the container out of heap (unit `build: a check over a set is asked in parts`, 2026-12-31).
ASSERT (SELECT COUNT(*) FROM <table> WHERE list = $1) = <n> AND (SELECT COUNT(*) FROM <table> WHERE list = $1
        AND ((_id = $2 AND CAST(_system_from AS VARCHAR) = $3) OR (_id = $4 AND CAST(_system_from AS VARCHAR) = $5))) = 2, 'check:0';
ASSERT (SELECT COUNT(*) FROM <table> WHERE list = $1
        AND ((_id = $2 AND CAST(_system_from AS VARCHAR) = $3) OR (_id = $4 AND CAST(_system_from AS VARCHAR) = $5))) = 2, 'check:0';
