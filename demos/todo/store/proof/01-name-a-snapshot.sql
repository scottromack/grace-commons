-- Name the moment a call reads at (XTDB 2.2.1): a READ ONLY transaction on the store's one connection. XTDB fixes
-- its snapshot at the first query, so every read the call makes in it answers at that one moment. Where the caller
-- hands a commit's await token (a reader on another connection than the commit's), it is set first, and XTDB waits
-- until that commit is indexed before the first query fixes the moment.
SET AWAIT_TOKEN = '<await token>';
BEGIN READ ONLY;
SELECT _id FROM <table> WHERE _id = $1;
