-- XTDB plans a check or a read only over a table some record has carried. A placeholder carrying every column is
-- written and erased in one transaction: the table and its columns exist, and no commit shows the placeholder in any
-- version (FOR ALL SYSTEM_TIME FOR ALL VALID_TIME answers nothing).
BEGIN READ WRITE;
INSERT INTO <table> RECORDS {_id: '_declare', list: '', state: '', note: ''};
ERASE FROM <table> WHERE _id = '_declare';
COMMIT;
