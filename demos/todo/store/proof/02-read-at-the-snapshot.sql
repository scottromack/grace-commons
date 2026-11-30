-- Read at the named moment, with each record's version: its _system_from as text (a JavaScript Date keeps only
-- milliseconds of the microseconds XTDB keeps, and a check against the rounded version fails).
SETTING SNAPSHOT_TOKEN = '<snapshot token>' SELECT *, CAST(_system_from AS VARCHAR) AS _version FROM <table> WHERE _id = $1;
