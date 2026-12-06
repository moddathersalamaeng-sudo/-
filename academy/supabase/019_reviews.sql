-- CIA Academy — Phase 19: practical work review (self-review on the device + optional human review here).
-- Run once in Supabase → SQL Editor. Adds tables and functions only; touches no existing table (profiles, user_data)
-- and no existing user. Undo: 019_reviews.down.sql.
-- Security model: learners insert their own request and read only their own rows; reviewers (listed in
-- cia_reviewers by the owner, in this editor) read the open queue and the requests they claimed, never their own;
-- every state change goes through the functions below. Reviewers never see a learner's e-mail.

begin;

create table if not exists public.cia_reviewers (
  user_id uuid primary key references auth.users(id) on delete cascade,
  display_name text not null check (length(display_name) between 2 and 80),
  role text not null default 'reviewer' check (role in ('reviewer', 'admin')),
  active boolean not null default true,
  created_at timestamptz not null default now()
);

create table if not exists public.cia_review_requests (
  id uuid primary key default gen_random_uuid(),
  reference text not null unique default ('CIA-R-' || to_char(now(), 'YYMM') || '-' || upper(substr(replace(gen_random_uuid()::text, '-', ''), 1, 6))),
  learner_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  learner_name text not null check (length(learner_name) between 2 and 80),
  kind text not null default 'assessment' check (kind in ('assessment', 'lab')),
  item_id text not null check (length(item_id) <= 120),
  attempt_id text not null check (length(attempt_id) <= 160),
  payload jsonb not null check (jsonb_typeof(payload) = 'object' and octet_length(payload::text) <= 65536),
  status text not null default 'open' check (status in ('open', 'assigned', 'completed', 'cancelled')),
  reviewer_id uuid references auth.users(id) on delete set null,
  reviewer_name text,
  result jsonb check (result is null or octet_length(result::text) <= 65536),
  created_at timestamptz not null default now(),
  assigned_at timestamptz,
  completed_at timestamptz,
  unique (learner_id, attempt_id)
);
create index if not exists cia_review_requests_status on public.cia_review_requests (status, created_at);

create table if not exists public.cia_review_events (
  id bigint generated always as identity primary key,
  request_id uuid not null references public.cia_review_requests(id) on delete cascade,
  actor uuid,
  action text not null,
  at timestamptz not null default now()
);

alter table public.cia_reviewers enable row level security;
alter table public.cia_review_requests enable row level security;
alter table public.cia_review_events enable row level security;

-- ---------------------------------------------------------------- helpers
create or replace function public.cia_reviewer_role() returns text
language sql stable security definer set search_path = public as $$
  select role from public.cia_reviewers where user_id = auth.uid() and active
$$;
create or replace function public.cia_is_reviewer() returns boolean
language sql stable security definer set search_path = public as $$
  select coalesce(public.cia_reviewer_role() in ('reviewer', 'admin'), false)
$$;

-- ---------------------------------------------------------------- policies
drop policy if exists reviewers_self on public.cia_reviewers;
create policy reviewers_self on public.cia_reviewers for select to authenticated using (user_id = auth.uid());

drop policy if exists req_learner_read on public.cia_review_requests;
create policy req_learner_read on public.cia_review_requests for select to authenticated using (learner_id = auth.uid());
drop policy if exists req_reviewer_read on public.cia_review_requests;
create policy req_reviewer_read on public.cia_review_requests for select to authenticated using (
  public.cia_is_reviewer() and learner_id <> auth.uid()
  and (status = 'open' or reviewer_id = auth.uid() or public.cia_reviewer_role() = 'admin'));
drop policy if exists req_learner_insert on public.cia_review_requests;
create policy req_learner_insert on public.cia_review_requests for insert to authenticated with check (
  learner_id = auth.uid() and status = 'open' and reviewer_id is null and reviewer_name is null and result is null
  and assigned_at is null and completed_at is null);
-- No update or delete policy: state changes only through the functions below.

drop policy if exists events_admin on public.cia_review_events;
create policy events_admin on public.cia_review_events for select to authenticated using (public.cia_reviewer_role() = 'admin');

revoke all on public.cia_reviewers, public.cia_review_requests, public.cia_review_events from anon;
revoke all on public.cia_reviewers, public.cia_review_requests, public.cia_review_events from authenticated;
grant select on public.cia_reviewers to authenticated;
grant select, insert on public.cia_review_requests to authenticated;
grant select on public.cia_review_events to authenticated;

-- ---------------------------------------------------------------- limits on insert
create or replace function public.cia_review_before_insert() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if (select count(*) from public.cia_review_requests where learner_id = new.learner_id and status in ('open', 'assigned')) >= 3 then
    raise exception 'too_many_open_requests' using errcode = 'P0001';
  end if;
  new.reference := 'CIA-R-' || to_char(now(), 'YYMM') || '-' || upper(substr(replace(gen_random_uuid()::text, '-', ''), 1, 6));
  new.created_at := now();
  return new;
end $$;
drop trigger if exists cia_review_before_insert on public.cia_review_requests;
create trigger cia_review_before_insert before insert on public.cia_review_requests for each row execute function public.cia_review_before_insert();

create or replace function public.cia_review_after_insert() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  insert into public.cia_review_events (request_id, actor, action) values (new.id, new.learner_id, 'request');
  return new;
end $$;
drop trigger if exists cia_review_after_insert on public.cia_review_requests;
create trigger cia_review_after_insert after insert on public.cia_review_requests for each row execute function public.cia_review_after_insert();

-- ---------------------------------------------------------------- state changes
create or replace function public.cia_cancel_review(p_id uuid) returns public.cia_review_requests
language plpgsql security definer set search_path = public as $$
declare r public.cia_review_requests;
begin
  update public.cia_review_requests set status = 'cancelled'
   where id = p_id and learner_id = auth.uid() and status = 'open' returning * into r;
  if r.id is null then raise exception 'not_allowed' using errcode = 'P0001'; end if;
  insert into public.cia_review_events (request_id, actor, action) values (p_id, auth.uid(), 'cancel');
  return r;
end $$;

create or replace function public.cia_claim_review(p_id uuid) returns public.cia_review_requests
language plpgsql security definer set search_path = public as $$
declare r public.cia_review_requests;
begin
  if not public.cia_is_reviewer() then raise exception 'not_a_reviewer' using errcode = 'P0001'; end if;
  update public.cia_review_requests q set status = 'assigned', reviewer_id = auth.uid(), assigned_at = now(),
         reviewer_name = (select display_name from public.cia_reviewers where user_id = auth.uid())
   where q.id = p_id and q.status = 'open' and q.learner_id <> auth.uid() returning * into r;
  if r.id is null then raise exception 'not_allowed' using errcode = 'P0001'; end if;
  insert into public.cia_review_events (request_id, actor, action) values (p_id, auth.uid(), 'claim');
  return r;
end $$;

create or replace function public.cia_release_review(p_id uuid) returns public.cia_review_requests
language plpgsql security definer set search_path = public as $$
declare r public.cia_review_requests;
begin
  update public.cia_review_requests set status = 'open', reviewer_id = null, reviewer_name = null, assigned_at = null
   where id = p_id and status = 'assigned' and (reviewer_id = auth.uid() or public.cia_reviewer_role() = 'admin') returning * into r;
  if r.id is null then raise exception 'not_allowed' using errcode = 'P0001'; end if;
  insert into public.cia_review_events (request_id, actor, action) values (p_id, auth.uid(), 'release');
  return r;
end $$;

-- result = {"items": {"<question_id>": {"picks": {"c1": "meets|partial|not_yet", …}, "feedback": "…"}}, "overall": "…"}
-- Every criterion of every item in the payload must be scored; feedback ≤ 4000 characters per item, overall ≤ 4000.
create or replace function public.cia_complete_review(p_id uuid, p_result jsonb) returns public.cia_review_requests
language plpgsql security definer set search_path = public as $$
declare r public.cia_review_requests; it jsonb; cr jsonb; pk text; n int := 0;
begin
  select * into r from public.cia_review_requests where id = p_id and status = 'assigned' and reviewer_id = auth.uid() for update;
  if r.id is null then raise exception 'not_allowed' using errcode = 'P0001'; end if;
  if jsonb_typeof(p_result) <> 'object' or jsonb_typeof(p_result->'items') <> 'object' then raise exception 'bad_result' using errcode = 'P0001'; end if;
  if length(coalesce(p_result->>'overall', '')) > 4000 then raise exception 'bad_result' using errcode = 'P0001'; end if;
  for it in select * from jsonb_array_elements(r.payload->'items') loop
    n := n + 1;
    if length(coalesce(p_result->'items'->(it->>'question_id')->>'feedback', '')) > 4000 then raise exception 'bad_result' using errcode = 'P0001'; end if;
    for cr in select * from jsonb_array_elements(it->'rubric') loop
      pk := p_result->'items'->(it->>'question_id')->'picks'->>(cr->>'id');
      if pk is null or pk not in ('meets', 'partial', 'not_yet') then raise exception 'unscored_criterion' using errcode = 'P0001'; end if;
    end loop;
  end loop;
  if n = 0 then raise exception 'bad_payload' using errcode = 'P0001'; end if;
  update public.cia_review_requests set status = 'completed', result = p_result, completed_at = now() where id = p_id returning * into r;
  insert into public.cia_review_events (request_id, actor, action) values (p_id, auth.uid(), 'complete');
  return r;
end $$;

revoke all on function public.cia_cancel_review(uuid), public.cia_claim_review(uuid), public.cia_release_review(uuid),
  public.cia_complete_review(uuid, jsonb), public.cia_is_reviewer(), public.cia_reviewer_role() from public, anon;
grant execute on function public.cia_cancel_review(uuid), public.cia_claim_review(uuid), public.cia_release_review(uuid),
  public.cia_complete_review(uuid, jsonb), public.cia_is_reviewer(), public.cia_reviewer_role() to authenticated;
revoke all on function public.cia_review_before_insert(), public.cia_review_after_insert() from public, anon, authenticated;

commit;

-- ---------------------------------------------------------------- the owner: add yourself (and later reviewers)
-- Sign in once on the platform with your e-mail, then run (replace the e-mail):
--   insert into public.cia_reviewers (user_id, display_name, role)
--   select id, 'مدثر سلامه', 'admin' from auth.users where email = 'you@example.com'
--   on conflict (user_id) do update set display_name = excluded.display_name, role = excluded.role, active = true;
-- Remove a reviewer:  update public.cia_reviewers set active = false where user_id = (select id from auth.users where email = '…');
