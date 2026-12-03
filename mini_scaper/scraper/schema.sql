-- runs: one row per crawl execution
CREATE TABLE IF NOT EXISTS runs (
  id              BIGSERIAL PRIMARY KEY,
  started_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
  finished_at     TIMESTAMPTZ,
  status          TEXT NOT NULL DEFAULT 'running'
                  CHECK (status IN ('running','done','failed')),
  pages_done      INT NOT NULL DEFAULT 0,
  pages_failed    INT NOT NULL DEFAULT 0
);

-- books: canonical identity (the "mapping.csv" analog)
CREATE TABLE IF NOT EXISTS books (
  book_key        TEXT PRIMARY KEY,          -- canonical URL/ISBN
  title           TEXT NOT NULL,
  category        TEXT,
  first_seen_at   TIMESTAMPTZ NOT NULL DEFAULT now(),
  last_seen_at    TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- jobs: the work queue
CREATE TABLE IF NOT EXISTS jobs (
  id              BIGSERIAL PRIMARY KEY,
  site            TEXT NOT NULL,
  category        TEXT,
  page_url        TEXT NOT NULL,
  status          TEXT NOT NULL DEFAULT 'pending'
                  CHECK (status IN ('pending','running','done','failed')),
  priority        INT NOT NULL DEFAULT 0,
  source          TEXT NOT NULL DEFAULT 'manual',
  attempts        INT NOT NULL DEFAULT 0,
  last_error      TEXT,
  created_at      TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS jobs_claim_idx
  ON jobs (status, priority DESC, created_at);

-- don't queue the same page twice while it's still pending/running
CREATE UNIQUE INDEX IF NOT EXISTS jobs_page_url_active_uniq
  ON jobs (page_url) WHERE status IN ('pending','running');

-- observations: append-only price history
CREATE TABLE IF NOT EXISTS observations (
  id              BIGSERIAL PRIMARY KEY,
  run_id          BIGINT NOT NULL REFERENCES runs(id),
  book_key        TEXT NOT NULL REFERENCES books(book_key),
  title           TEXT NOT NULL,
  category        TEXT,
  price           NUMERIC(10,2) NOT NULL,
  currency        CHAR(3) NOT NULL DEFAULT 'GBP',
  availability    TEXT,
  rating          SMALLINT,
  source_url      TEXT NOT NULL,
  observed_at     TIMESTAMPTZ NOT NULL DEFAULT now(),
  parser_version  TEXT NOT NULL,
  UNIQUE (book_key, run_id)                  -- idempotency per run
);

CREATE INDEX IF NOT EXISTS observations_book_time_idx
  ON observations (book_key, observed_at DESC);