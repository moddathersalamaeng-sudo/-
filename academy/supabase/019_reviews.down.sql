-- Undo Phase 19 (removes the review tables, their data and functions; nothing else).
begin;
drop function if exists public.cia_cancel_review(uuid);
drop function if exists public.cia_claim_review(uuid);
drop function if exists public.cia_release_review(uuid);
drop function if exists public.cia_complete_review(uuid, jsonb);
drop table if exists public.cia_review_events;
drop table if exists public.cia_review_requests;
drop table if exists public.cia_reviewers;
drop function if exists public.cia_review_before_insert();
drop function if exists public.cia_review_after_insert();
drop function if exists public.cia_is_reviewer();
drop function if exists public.cia_reviewer_role();
commit;
