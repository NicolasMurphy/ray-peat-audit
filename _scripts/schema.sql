PRAGMA foreign_keys = ON;
PRAGMA journal_mode = WAL;

CREATE TABLE IF NOT EXISTS articles (
    article_id TEXT PRIMARY KEY,
    url TEXT NOT NULL UNIQUE,
    title TEXT NOT NULL,
    raw_copyright TEXT,
    wayback_first_seen TEXT,
    wayback_last_seen TEXT,
    wayback_snapshot_count INTEGER DEFAULT 0,
    wayback_first_url TEXT,
    latest_cited_year INTEGER,
    word_count INTEGER,
    raw_html_path TEXT,
    clean_text_path TEXT,
    content_sha256 TEXT,
    fetched_at TEXT,
    extraction_status TEXT NOT NULL DEFAULT 'pending'
        CHECK(extraction_status IN ('pending', 'fetched', 'extracted', 'canonicalized'))
);

CREATE TABLE IF NOT EXISTS sources (
    source_id TEXT PRIMARY KEY,
    canonical_citation TEXT NOT NULL,
    first_author TEXT,
    authors TEXT,
    year INTEGER,
    title TEXT,
    journal_or_venue TEXT,
    source_type TEXT NOT NULL DEFAULT 'journal_article'
        CHECK(source_type IN ('journal_article', 'book', 'regulator_doc', 'news_or_press', 'conference', 'thesis', 'other')),
    doi TEXT,
    pmid TEXT,
    pmcid TEXT,
    openalex_id TEXT,
    canonical_url TEXT,
    language TEXT,
    region_note TEXT,
    resolution_method TEXT DEFAULT 'unresolved',
    retrieval_status TEXT NOT NULL DEFAULT 'pending'
        CHECK(retrieval_status IN ('pending', 'full_text', 'abstract_only', 'metadata_only', 'unretrievable')),
    source_findings_summary TEXT,
    retrieval_search_log TEXT,
    verified_at TEXT
);

CREATE TABLE IF NOT EXISTS article_references (
    ref_id INTEGER PRIMARY KEY AUTOINCREMENT,
    article_id TEXT NOT NULL REFERENCES articles(article_id) ON DELETE CASCADE,
    ref_index INTEGER NOT NULL,
    raw_text TEXT NOT NULL,
    parsed_authors TEXT,
    parsed_year INTEGER,
    parsed_journal TEXT,
    parsed_title TEXT,
    canonical_source_id TEXT REFERENCES sources(source_id),
    UNIQUE(article_id, ref_index)
);

CREATE TABLE IF NOT EXISTS claims (
    claim_id TEXT PRIMARY KEY,
    slug TEXT NOT NULL UNIQUE,
    canonical_statement TEXT NOT NULL,
    claim_tier TEXT NOT NULL DEFAULT 'thesis'
        CHECK(claim_tier IN ('thesis', 'background_trivia')),
    claim_type TEXT NOT NULL
        CHECK(claim_type IN ('physiological', 'mechanistic', 'clinical_outcome', 'pharmacological', 'dietary', 'historical_institutional')),
    subject_entity TEXT,
    object_entity TEXT,
    biological_context TEXT,
    proposed_mechanism TEXT,
    citation_rollup TEXT
        CHECK(citation_rollup IN ('always_cited', 'mixed', 'inferred_only', 'vague_only', 'always_bare')),
    first_asserted_date TEXT,
    date_precision TEXT
        CHECK(date_precision IN ('exact', 'year', 'wayback_upper_bound', 'citation_lower_bound', 'date_range', 'indeterminate')),
    date_provenance TEXT,
    verification_status TEXT NOT NULL DEFAULT 'unverified'
        CHECK(verification_status IN ('unverified', 'sources_audited', 'verified')),
    phenomenon_status TEXT
        CHECK(phenomenon_status IN ('confirmed', 'partially_confirmed', 'mixed_or_contested', 'refuted', 'unverifiable')),
    mechanism_status TEXT
        CHECK(mechanism_status IN ('confirmed', 'partially_right', 'wrong_mechanism', 'plausible_untested', 'unverifiable', 'none_proposed')),
    evidence_scope TEXT
        CHECK(evidence_scope IN ('human_rct_or_regulator', 'human_observational', 'animal_in_vivo', 'in_vitro_only', 'unreplicated_historical', 'none_found')),
    confidence TEXT
        CHECK(confidence IN ('high', 'medium', 'low')),
    phenomenon_rationale TEXT,
    mechanism_rationale TEXT,
    field_first_primary_year INTEGER,
    field_consensus_year INTEGER,
    timing_vs_field TEXT
        CHECK(timing_vs_field IN ('ahead_of_field', 'concurrent', 'citing_established', 'behind_or_outdated', 'divergent_no_consensus', 'indeterminate')),
    timing_rationale TEXT,
    own_source_contradicts TEXT NOT NULL DEFAULT 'unverified'
        CHECK(own_source_contradicts IN ('unverified', 'not_applicable', 'no', 'contradicts_phenomenon', 'contradicts_mechanism', 'contradicts_both')),
    own_source_contradiction_count INTEGER NOT NULL DEFAULT 0,
    own_source_contradiction_note TEXT,
    verified_at TEXT
);

CREATE TABLE IF NOT EXISTS claim_occurrences (
    occurrence_id INTEGER PRIMARY KEY AUTOINCREMENT,
    claim_id TEXT NOT NULL REFERENCES claims(claim_id) ON DELETE CASCADE,
    article_id TEXT NOT NULL REFERENCES articles(article_id) ON DELETE CASCADE,
    paragraph_index INTEGER,
    section_heading TEXT,
    verbatim_quote TEXT NOT NULL,
    local_proposed_mechanism TEXT,
    attribution_status TEXT NOT NULL
        CHECK(attribution_status IN ('explicitly_cited', 'bibliography_inferred', 'vague_attribution', 'asserted_bare')),
    attribution_note TEXT,
    wayback_earliest_seen TEXT,
    occurrence_role TEXT NOT NULL DEFAULT 'thesis_assertion'
        CHECK(occurrence_role IN ('thesis_assertion', 'adduced_evidence', 'background_setup')),
    origin_claim_id TEXT,
    merge_rationale TEXT
);

CREATE TABLE IF NOT EXISTS dropped_claims (
    original_claim_id TEXT PRIMARY KEY,
    canonical_statement TEXT NOT NULL,
    claim_type TEXT,
    articles_json TEXT,
    verbatim_quotes_json TEXT,
    drop_rationale TEXT NOT NULL,
    dropped_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS claim_source_links (
    link_id INTEGER PRIMARY KEY AUTOINCREMENT,
    claim_id TEXT NOT NULL REFERENCES claims(claim_id) ON DELETE CASCADE,
    source_id TEXT NOT NULL REFERENCES sources(source_id) ON DELETE CASCADE,
    article_id TEXT NOT NULL REFERENCES articles(article_id) ON DELETE CASCADE,
    occurrence_id INTEGER REFERENCES claim_occurrences(occurrence_id) ON DELETE SET NULL,
    attribution_type TEXT NOT NULL
        CHECK(attribution_type IN ('explicitly_cited', 'bibliography_inferred')),
    citation_fidelity TEXT
        CHECK(citation_fidelity IN ('supports', 'extrapolates', 'contradicts', 'misrepresents', 'tangential', 'unretrievable')),
    contradiction_axis TEXT NOT NULL DEFAULT 'none'
        CHECK(contradiction_axis IN ('none', 'phenomenon', 'mechanism', 'both')),
    fidelity_note TEXT,
    UNIQUE(claim_id, source_id, article_id)
);

CREATE TABLE IF NOT EXISTS corpus_saturation_log (
    step_order INTEGER PRIMARY KEY,
    article_id TEXT NOT NULL UNIQUE REFERENCES articles(article_id) ON DELETE CASCADE,
    raw_occurrences INTEGER NOT NULL,
    distinct_claims INTEGER NOT NULL,
    new_claims INTEGER NOT NULL,
    duplicate_claims INTEGER NOT NULL,
    cumulative_claims INTEGER NOT NULL,
    article_collapse_rate REAL NOT NULL,
    recorded_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS claim_relations (
    from_claim_id TEXT NOT NULL REFERENCES claims(claim_id) ON DELETE CASCADE,
    to_claim_id TEXT NOT NULL REFERENCES claims(claim_id) ON DELETE CASCADE,
    relation_type TEXT NOT NULL
        CHECK(relation_type IN ('upstream_of', 'specializes', 'contradicts', 'related_to')),
    note TEXT,
    PRIMARY KEY (from_claim_id, to_claim_id, relation_type)
);

CREATE TABLE IF NOT EXISTS verification_evidence (
    evidence_id INTEGER PRIMARY KEY AUTOINCREMENT,
    claim_id TEXT NOT NULL REFERENCES claims(claim_id) ON DELETE CASCADE,
    citation_label TEXT NOT NULL,
    url TEXT NOT NULL,
    doi TEXT,
    pmid TEXT,
    pub_year INTEGER,
    source_tier TEXT NOT NULL
        CHECK(source_tier IN ('primary_literature', 'systematic_review_or_meta', 'regulator_document', 'authoritative_monograph')),
    stance TEXT NOT NULL
        CHECK(stance IN ('supports_phenomenon', 'refutes_phenomenon', 'qualifies_phenomenon', 'supports_mechanism', 'refutes_mechanism', 'establishes_timeline', 'context')),
    doi_pmid_validated INTEGER NOT NULL DEFAULT 0,
    notes TEXT
);

CREATE TABLE IF NOT EXISTS search_logs (
    log_id INTEGER PRIMARY KEY AUTOINCREMENT,
    target_type TEXT NOT NULL CHECK(target_type IN ('source', 'claim')),
    target_id TEXT NOT NULL,
    tool_or_db TEXT NOT NULL,
    query TEXT NOT NULL,
    result_count INTEGER,
    summary TEXT,
    searched_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_occ_claim ON claim_occurrences(claim_id);
CREATE INDEX IF NOT EXISTS idx_occ_article ON claim_occurrences(article_id);
CREATE INDEX IF NOT EXISTS idx_csl_claim ON claim_source_links(claim_id);
CREATE INDEX IF NOT EXISTS idx_csl_source ON claim_source_links(source_id);
CREATE INDEX IF NOT EXISTS idx_ar_article ON article_references(article_id);
CREATE INDEX IF NOT EXISTS idx_ar_source ON article_references(canonical_source_id);
CREATE INDEX IF NOT EXISTS idx_ve_claim ON verification_evidence(claim_id);
CREATE INDEX IF NOT EXISTS idx_sl_target ON search_logs(target_type, target_id);

DROP VIEW IF EXISTS v_source_priority_queue;
CREATE VIEW v_source_priority_queue AS
WITH claim_src_counts AS (
    SELECT claim_id, COUNT(DISTINCT source_id) AS src_cnt
    FROM claim_source_links
    GROUP BY claim_id
)
SELECT
    s.source_id,
    s.canonical_citation,
    s.first_author,
    s.year,
    s.journal_or_venue,
    s.doi,
    s.pmid,
    s.retrieval_status,
    COUNT(DISTINCT csl.claim_id) AS dependent_claim_count,
    COUNT(DISTINCT CASE WHEN csc.src_cnt = 1 THEN csl.claim_id END) AS sole_source_claim_count,
    COUNT(DISTINCT ar.article_id) AS listed_in_article_count,
    COUNT(DISTINCT csl.article_id) AS cited_in_article_count,
    SUM(CASE WHEN csl.attribution_type = 'explicitly_cited' THEN 1 ELSE 0 END) AS explicit_link_count,
    SUM(CASE WHEN csl.attribution_type = 'bibliography_inferred' THEN 1 ELSE 0 END) AS inferred_link_count
FROM sources s
LEFT JOIN claim_source_links csl ON csl.source_id = s.source_id
LEFT JOIN claim_src_counts csc ON csc.claim_id = csl.claim_id
LEFT JOIN article_references ar ON ar.canonical_source_id = s.source_id
GROUP BY s.source_id
ORDER BY
    dependent_claim_count DESC,
    sole_source_claim_count DESC,
    listed_in_article_count DESC,
    explicit_link_count DESC,
    s.year ASC,
    s.source_id ASC;

DROP VIEW IF EXISTS v_bare_claim_queue;
CREATE VIEW v_bare_claim_queue AS
SELECT
    c.claim_id,
    c.canonical_statement,
    c.claim_type,
    c.citation_rollup,
    c.verification_status,
    COUNT(DISTINCT co.article_id) AS article_count,
    COUNT(DISTINCT cr.to_claim_id) AS downstream_claim_count
FROM claims c
LEFT JOIN claim_source_links csl ON csl.claim_id = c.claim_id
LEFT JOIN claim_occurrences co ON co.claim_id = c.claim_id
LEFT JOIN claim_relations cr ON cr.from_claim_id = c.claim_id AND cr.relation_type = 'upstream_of'
WHERE csl.link_id IS NULL
GROUP BY c.claim_id
ORDER BY article_count DESC, downstream_claim_count DESC, c.claim_id ASC;

DROP VIEW IF EXISTS v_claim_readiness;
CREATE VIEW v_claim_readiness AS
SELECT
    c.claim_id,
    c.canonical_statement,
    c.verification_status,
    COUNT(DISTINCT co.article_id) AS article_count,
    COUNT(DISTINCT csl.source_id) AS total_cited_sources,
    COUNT(DISTINCT CASE WHEN s.retrieval_status != 'pending' THEN csl.source_id END) AS audited_sources,
    COUNT(DISTINCT CASE WHEN s.retrieval_status = 'unretrievable' THEN csl.source_id END) AS unretrievable_sources
FROM claims c
LEFT JOIN claim_occurrences co ON co.claim_id = c.claim_id
LEFT JOIN claim_source_links csl ON csl.claim_id = c.claim_id
LEFT JOIN sources s ON s.source_id = csl.source_id
GROUP BY c.claim_id
ORDER BY total_cited_sources DESC, article_count DESC, c.claim_id ASC;
