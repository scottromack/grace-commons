-- Name the current moment (XTDB 2.2.1). On a connection that may not have seen this store's last commit, the await
-- token of that commit is set first, so the moment named is at or after it.
SET AWAIT_TOKEN = '<await token>';
SHOW SNAPSHOT_TOKEN;
