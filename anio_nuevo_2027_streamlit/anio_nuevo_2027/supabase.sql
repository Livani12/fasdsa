create table public.deseos(
  id uuid primary key default gen_random_uuid(),
  nombre text not null check (char_length(btrim(nombre)) between 1 and 40),
  deseo text not null check (char_length(btrim(deseo)) between 1 and 1000),
  fecha date not null default (now() at time zone 'America/Lima')::date,
  hora time not null default (now() at time zone 'America/Lima')::time(0)
);
create table public.admins(user_id uuid primary key references auth.users on delete cascade);
alter table public.deseos enable row level security;
alter table public.admins enable row level security;
revoke all on public.deseos, public.admins from anon, authenticated;
grant insert (nombre, deseo) on public.deseos to anon, authenticated;
grant select, delete on public.deseos to authenticated;
grant select on public.admins to authenticated;
create policy yo on public.admins for select to authenticated using (user_id = auth.uid());
create policy enviar on public.deseos for insert to anon, authenticated with check (true);
create policy leer on public.deseos for select to authenticated
  using (exists (select 1 from public.admins where user_id = auth.uid()));
create policy borrar on public.deseos for delete to authenticated
  using (exists (select 1 from public.admins where user_id = auth.uid()));
alter publication supabase_realtime add table public.deseos;
