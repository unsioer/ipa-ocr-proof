-- Run once in the proofreading schema. Enable the cache only after all three
-- triggers exist. The counter and event commit/roll back in the same transaction.
SET SESSION lock_wait_timeout=5;
CREATE TRIGGER proof_navigation_insert AFTER INSERT ON review_events
FOR EACH ROW UPDATE settings SET value=CAST(value AS UNSIGNED)+1
WHERE `key`='navigation_generation' AND NEW.shared=1;
CREATE TRIGGER proof_navigation_update AFTER UPDATE ON review_events
FOR EACH ROW UPDATE settings SET value=CAST(value AS UNSIGNED)+1024
WHERE `key`='navigation_generation' AND (OLD.shared=1 OR NEW.shared=1);
CREATE TRIGGER proof_navigation_delete AFTER DELETE ON review_events
FOR EACH ROW UPDATE settings SET value=CAST(value AS UNSIGNED)+1024
WHERE `key`='navigation_generation' AND OLD.shared=1;
INSERT INTO settings (`key`,value)
SELECT 'navigation_generation',COALESCE(MAX(seq),0) FROM review_events WHERE shared=1;
