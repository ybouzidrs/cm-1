-- Atelier d'évaluations : base de données (phase 1)
-- À coller dans Supabase > SQL Editor > New query, puis « Run ».

create table if not exists public.evaluations (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null default auth.uid() references auth.users (id) on delete cascade,
  titre text not null,
  matiere text not null,
  meta jsonb not null,
  data jsonb not null,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists evaluations_user_created on public.evaluations (user_id, created_at desc);

-- Journal des générations : sert aux limites d'usage et au suivi des coûts.
create table if not exists public.generations (
  id bigint generated always as identity primary key,
  user_id uuid not null default auth.uid() references auth.users (id) on delete cascade,
  evaluation_id uuid references public.evaluations (id) on delete set null,
  kind text not null,
  model text not null,
  input_tokens integer not null default 0,
  output_tokens integer not null default 0,
  cost_usd numeric(10, 5) not null default 0,
  created_at timestamptz not null default now()
);
create index if not exists generations_user_created on public.generations (user_id, created_at desc);

-- Sécurité ligne par ligne : chacun ne voit et ne modifie que ses propres données.
alter table public.evaluations enable row level security;
alter table public.generations enable row level security;

drop policy if exists "evaluations: lecture" on public.evaluations;
drop policy if exists "evaluations: ajout" on public.evaluations;
drop policy if exists "evaluations: modification" on public.evaluations;
drop policy if exists "evaluations: suppression" on public.evaluations;
create policy "evaluations: lecture" on public.evaluations for select to authenticated using (user_id = (select auth.uid()));
create policy "evaluations: ajout" on public.evaluations for insert to authenticated with check (user_id = (select auth.uid()));
create policy "evaluations: modification" on public.evaluations for update to authenticated using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
create policy "evaluations: suppression" on public.evaluations for delete to authenticated using (user_id = (select auth.uid()));

-- Le journal se lit et s'ajoute, mais ne se modifie ni ne s'efface (sinon on pourrait remettre son compteur à zéro).
drop policy if exists "generations: lecture" on public.generations;
drop policy if exists "generations: ajout" on public.generations;
create policy "generations: lecture" on public.generations for select to authenticated using (user_id = (select auth.uid()));
create policy "generations: ajout" on public.generations for insert to authenticated with check (user_id = (select auth.uid()));
