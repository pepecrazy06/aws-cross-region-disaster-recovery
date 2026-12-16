USE drdb;
CREATE TABLE IF NOT EXISTS markers (
 id CHAR(36) PRIMARY KEY,
 utc VARCHAR(40) NOT NULL,
 note VARCHAR(200) NOT NULL
) CHARACTER SET utf8mb4;
-- Run once as admin on Primary. Store the returned password privately.
CREATE USER 'drapp'@'%' IDENTIFIED BY RANDOM PASSWORD REQUIRE SSL;
GRANT SELECT, INSERT ON drdb.markers TO 'drapp'@'%';
