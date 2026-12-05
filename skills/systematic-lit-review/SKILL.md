---
name: systematic-lit-review
description: "Conduct a professional systematic (or scoping) literature review for a dissertation or article, in the PRISMA 2020 style: protocol, search strings, databases, screening log, extraction table, thematic synthesis by approaches and levels, research gaps and conclusions, with every claim tied to a verified source. Built for socio-legal and public-policy topics (e.g. corruption and anti-corruption policy), output in Russian with GOST R 7.0.5-2008 footnotes unless the user asks otherwise. Use when the user asks to 'провести обзор литературы', 'систематический обзор', 'найди подобные работы до 2026', 'обзор подходов и авторов', 'state of the art', 'literature review with conclusions'. Not for a single paper summary (use research-litnote) or for checking a bibliography only (use citation-check)."
---

# Systematic literature review

A review a dissertation committee can trust: reproducible search, explicit
criteria, a table of what each source says, and conclusions that follow from
the table — never from memory.

## Hard rules

1. **No invented sources.** Every author, title, year, journal, DOI and page
   comes from a tool result or a file the user supplied. If a detail cannot be
   checked, mark it `[не проверено]`.
2. **Read before you cite.** A source enters the synthesis only after its
   abstract (minimum) or full text (preferred) has been read. Say which.
3. **Quote with page numbers** from full texts; abstracts are paraphrased only.
4. **Keep the log.** Every search: database, exact query, filters, date run,
   number of hits. This is the PRISMA flow.
5. **Flag defects in sources** (e.g. text pasted from another paper, wrong
   years, broken tables) instead of silently reusing them.

## Tools, in order of preference

| Need | Tool |
|---|---|
| Find peer-reviewed reviews and studies | `mcp__Consensus__search` (use `study_types` = systematic review / literature review / meta-analysis when the user wants reviews; `page_size` 100–300 for breadth; max 3 calls at once, wait 30 s on rate limit) |
| Grey literature (U4, OECD, UNDP, World Bank, TI, ICLD, Basel Institute) | `WebSearch`, then the `web-fetch` agent or `curl` to read the PDF |
| Verify a reference / get DOI metadata | `research-desk` reference-lookup tools (`verify_reference`, `lookup_reference`, `search_works`), else WebSearch |
| One paper → structured note | skill `research-desk:research-litnote` |
| 2–5 papers side by side | skill `research-desk:paper-compare` |
| Draft the review section | skill `research-desk:related-work` |
| Check the final bibliography | skill `research-desk:citation-check` |
| Read uploaded PDFs | `pdftotext -layout` then Read; or Read with `pages` |

If a site is blocked by the network policy, ask to allow the exact host
(environment tools) or ask the user to upload the PDF. Never fill the gap from memory.

## Workflow

### 1. Protocol (agree with the user before searching)
- Research question(s) in PICO/SPIDER-like form adapted to law and policy:
  *object* (e.g. anti-corruption policy), *level* (global / national / local),
  *approach* (principal–agent, collective action, social norms, legal pluralism…),
  *region* (e.g. Central Asia, post-Soviet), *period* (e.g. 2015–2026).
- Inclusion/exclusion: document types, languages (EN/RU/UZ), period, disciplines.
- Databases: Consensus (Semantic Scholar + OpenAlex), plus Web of Science /
  Scopus / eLIBRARY / CyberLeninka if the user can export results.

### 2. Search
- Build 3–6 query blocks (concept × approach × region). Log each run.
- Snowball: references and citing works of the 5–10 anchor reviews.

### 3. Screening
- Title/abstract screen → full-text screen. Record reason for every exclusion.
- Produce PRISMA counts: identified → duplicates removed → screened → full text → included.

### 4. Extraction table (one row per included source)
`Автор(ы) | Год | Тип (SR/обзор/эмпирика/теория) | Уровень (G/N/L/многоуровн.) | Подход | Регион | Метод | Главный вывод | Рекомендации | Стр.`

### 5. Synthesis
- Group by **theoretical approach** and by **level**; show which approaches
  dominate in which period and region.
- Contrast: where reviews agree, where they conflict, what evidence is thin.
- Identify **gaps** (e.g. local level, qualitative methods, Central Asia).
- Link to the user's own object (e.g. Uzbekistan's legislation) only as an
  explicit, labelled bridge — not as a finding of the reviewed sources.

### 6. Output
- Russian academic prose; foreign names in Russian with original in brackets
  at first mention; footnotes per ГОСТ Р 7.0.5–2008, foreign sources in Latin script.
- Deliverables: (a) review text with conclusions, (b) extraction table,
  (c) PRISMA flow numbers + search log, (d) bibliography, (e) list of
  `[не проверено]` items for the user to confirm.
- Run `citation-check` on the bibliography before handing over.
