-- AI law assistant: daily usage per visitor (user id or IP) and a cache of answers to identical questions.
create table ai_usage (
  key    text not null,
  day    date not null,
  count  integer not null default 0,
  primary key (key, day)
);
alter table ai_usage enable row level security;

create table ai_cache (
  hash        text primary key,
  answer      text not null,
  sources     jsonb not null default '[]',
  created_at  timestamptz not null default now()
);
alter table ai_cache enable row level security;
