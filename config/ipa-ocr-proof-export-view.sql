CREATE ALGORITHM=TEMPTABLE SQL SECURITY DEFINER VIEW export_shared_reviews AS
SELECT seq, user_id, payload FROM review_events WHERE shared=1;
