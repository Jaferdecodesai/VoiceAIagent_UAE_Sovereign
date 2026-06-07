-- AqionVox MVP CRM timeline schema.
-- Apply after creating the Supabase project. Review RLS policies before production.

create extension if not exists "pgcrypto";

create table if not exists contacts (
  id uuid primary key default gen_random_uuid(),
  tenant_id text not null,
  full_name text,
  phone_e164 text not null,
  email text,
  preferred_language text default 'ar-en',
  lead_status text default 'new',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (tenant_id, phone_e164)
);

create table if not exists conversations (
  id uuid primary key default gen_random_uuid(),
  tenant_id text not null,
  contact_id uuid references contacts(id),
  channel text not null check (channel in ('voice', 'whatsapp', 'manual')),
  vertical text not null default 'general',
  intent text,
  agent_name text,
  status text not null default 'open',
  started_at timestamptz not null default now(),
  ended_at timestamptz
);

create table if not exists call_events (
  id uuid primary key default gen_random_uuid(),
  tenant_id text not null,
  conversation_id uuid references conversations(id),
  provider text not null,
  provider_call_id text not null,
  event_type text not null,
  payload jsonb not null default '{}'::jsonb,
  idempotency_key text not null,
  created_at timestamptz not null default now(),
  unique (provider, idempotency_key)
);

create table if not exists transcripts (
  id uuid primary key default gen_random_uuid(),
  tenant_id text not null,
  conversation_id uuid references conversations(id),
  language text,
  transcript_text text,
  transcript_json jsonb not null default '{}'::jsonb,
  summary text,
  confidence numeric,
  created_at timestamptz not null default now()
);

create table if not exists recording_refs (
  id uuid primary key default gen_random_uuid(),
  tenant_id text not null,
  conversation_id uuid references conversations(id),
  storage_provider text not null default 'aws_s3',
  bucket text not null,
  object_key text not null,
  signed_url_expires_at timestamptz,
  created_at timestamptz not null default now()
);

create table if not exists booking_events (
  id uuid primary key default gen_random_uuid(),
  tenant_id text not null,
  conversation_id uuid references conversations(id),
  provider text not null default 'cal.com',
  provider_booking_id text,
  booking_status text not null default 'pending',
  scheduled_for timestamptz,
  payload jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now()
);

create table if not exists whatsapp_logs (
  id uuid primary key default gen_random_uuid(),
  tenant_id text not null,
  contact_id uuid references contacts(id),
  conversation_id uuid references conversations(id),
  provider text not null,
  provider_message_id text,
  template_name text,
  direction text not null check (direction in ('inbound', 'outbound')),
  status text not null default 'queued',
  payload jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now()
);

create table if not exists workflow_runs (
  id uuid primary key default gen_random_uuid(),
  tenant_id text not null,
  conversation_id uuid references conversations(id),
  workflow_name text not null,
  status text not null default 'queued',
  idempotency_key text not null,
  last_error text,
  payload jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (workflow_name, idempotency_key)
);

alter table contacts enable row level security;
alter table conversations enable row level security;
alter table call_events enable row level security;
alter table transcripts enable row level security;
alter table recording_refs enable row level security;
alter table booking_events enable row level security;
alter table whatsapp_logs enable row level security;
alter table workflow_runs enable row level security;
