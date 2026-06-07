-- AqionVox MVP security hardening.
-- Apply after 001_crm_timeline.sql and before connecting browser CRM views to real records.

alter table contacts
  add column if not exists whatsapp_opt_in boolean not null default false,
  add column if not exists whatsapp_opt_in_source text,
  add column if not exists whatsapp_opt_in_at timestamptz;

create table if not exists whatsapp_template_registry (
  id uuid primary key default gen_random_uuid(),
  tenant_id text not null,
  provider text not null check (provider in ('unifonic', '360dialog', 'meta', 'twilio')),
  template_name text not null,
  language text not null default 'ar',
  status text not null check (status in ('draft', 'submitted', 'approved', 'rejected', 'paused')),
  approved_at timestamptz,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (tenant_id, provider, template_name, language)
);

alter table whatsapp_template_registry enable row level security;

create or replace function current_tenant_id()
returns text
language sql
stable
as $$
  select nullif(current_setting('request.jwt.claims', true)::jsonb ->> 'tenant_id', '')
$$;

create or replace function can_send_whatsapp_message(
  p_tenant_id text,
  p_contact_id uuid,
  p_provider text,
  p_template_name text,
  p_language text default 'ar'
)
returns boolean
language sql
stable
as $$
  select exists (
    select 1
    from contacts c
    join whatsapp_template_registry wtr
      on wtr.tenant_id = c.tenant_id
     and wtr.provider = p_provider
     and wtr.template_name = p_template_name
     and wtr.language = p_language
     and wtr.status = 'approved'
    where c.id = p_contact_id
      and c.tenant_id = p_tenant_id
      and c.whatsapp_opt_in = true
      and c.whatsapp_opt_in_source is not null
      and c.phone_e164 is not null
  );
$$;

drop policy if exists contacts_tenant_select on contacts;
create policy contacts_tenant_select on contacts
  for select
  using (tenant_id = current_tenant_id());

drop policy if exists conversations_tenant_select on conversations;
create policy conversations_tenant_select on conversations
  for select
  using (tenant_id = current_tenant_id());

drop policy if exists call_events_tenant_select on call_events;
create policy call_events_tenant_select on call_events
  for select
  using (tenant_id = current_tenant_id());

drop policy if exists transcripts_tenant_select on transcripts;
create policy transcripts_tenant_select on transcripts
  for select
  using (tenant_id = current_tenant_id());

drop policy if exists recording_refs_tenant_select on recording_refs;
create policy recording_refs_tenant_select on recording_refs
  for select
  using (tenant_id = current_tenant_id());

drop policy if exists booking_events_tenant_select on booking_events;
create policy booking_events_tenant_select on booking_events
  for select
  using (tenant_id = current_tenant_id());

drop policy if exists whatsapp_logs_tenant_select on whatsapp_logs;
create policy whatsapp_logs_tenant_select on whatsapp_logs
  for select
  using (tenant_id = current_tenant_id());

drop policy if exists workflow_runs_tenant_select on workflow_runs;
create policy workflow_runs_tenant_select on workflow_runs
  for select
  using (tenant_id = current_tenant_id());

drop policy if exists whatsapp_template_registry_tenant_select on whatsapp_template_registry;
create policy whatsapp_template_registry_tenant_select on whatsapp_template_registry
  for select
  using (tenant_id = current_tenant_id());

-- Browser users get tenant-scoped read policies only at this stage.
-- Contact mutations, consent updates, and webhook ingestion should run through
-- server-side service-role code or audited SECURITY DEFINER RPCs with strict
-- input validation. Add narrower write policies only after the dashboard
-- mutation surface is finalized.
drop policy if exists contacts_tenant_update_safe_fields on contacts;
