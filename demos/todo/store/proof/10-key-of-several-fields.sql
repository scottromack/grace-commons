-- A key of several fields (XTDB 2.2.1): an atom identifying a record by two fields (Ordering's entry: list id and item
-- id) keeps the key text keyOf makes, the JSON text of the fields in the key's order, as the row's _id. A text _id is
-- read, checked and taken out exactly as a one-field key's is: $1 and $2 share the list and differ in the item; the key
-- read finds $1 alone, the commit that takes $1 out leaves $2, and the set read of the list answers $2 alone.
INSERT INTO <table> RECORDS {_id: $1, list: 'p10', state: 'open', note: NULL};
INSERT INTO <table> RECORDS {_id: $1, list: 'p10', state: 'open', note: NULL};
SELECT _id FROM <table> FOR VALID_TIME AS OF TIMESTAMP '9999-12-31T23:59:59Z' WHERE _id = $1;
DELETE FROM <table> WHERE _id = $1;
SELECT _id FROM <table> FOR VALID_TIME AS OF TIMESTAMP '9999-12-31T23:59:59Z' WHERE list = 'p10' ORDER BY _id;
