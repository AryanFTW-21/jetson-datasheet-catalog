# NVIDIA Marketplace: datasheet → catalog → agent

A pre-sales demo for **NVIDIA Marketplace**, a prospect that sells NVIDIA Jetson
modules and partner systems built on them. The work has three parts:

1. **Ingestion pipeline (Python, no LLM).** 20 datasheet PDFs go in and one Excel
   catalog comes out: [`out/jetson_catalog.xlsx`](out/jetson_catalog.xlsx). The
   source datasheet and page of every value are recorded.
2. **Agent.** A product assistant grounded only in that catalog
   ([`agent/`](agent/)).
3. **Demo Pack.** The Sales rep's brief for the call
   ([PDF](demo/DEMO_PACK.pdf) · [Markdown](demo/DEMO_PACK.md)).

**Videos:** [Loom 1: solution walkthrough](https://www.loom.com/share/976146642bab4257967ecb15d1b823b2) · [Loom 2: simulated demo call](https://www.loom.com/share/7238145d857647c68a3a209e7df467fd)

| | |
|---|---|
| Products | 20 (12 modules, 2 developer kits, 1 board kit, 5 partner edge systems) |
| Values extracted | 609 values, each with datasheet + page; 0 of 77 distinct table attributes left unmapped |
| **Accuracy** | **100% of 1,775 cells** (20 products × 89 of the 96 columns) against independently labelled ground truth ([report](out/eval_report.md), [scope](#accuracy)) |
| QA findings | 17 warnings, 26 info: conflicts between datasheets, dGPU-inflated TOPS, contradictions, EOL parts ([QA sheet](out/qa.csv)) |
| Runtime | ~0.4 s for 20 PDFs; deterministic (same PDFs → identical catalog) |
| Tests | 56 passing, plus 1 known failure documenting an unsupported layout |

### Where each part of the brief is answered

| Brief asks for | Where |
|---|---|
| Which information matters, and why | [`docs/datasheet-analysis.md`](docs/datasheet-analysis.md) |
| How to run it | [How to run](#how-to-run) |
| Diagram of the end-to-end workflow | [End-to-end workflow](#end-to-end-workflow) |
| Catalog format, and why | [Catalog format](#catalog-format) |
| Where extraction fell short | [Where the extraction fell short](#where-the-extraction-fell-short) |
| What would break with a different layout | [Different layout](#what-would-break-if-the-datasheets-came-in-a-different-layout) |
| Where an LLM would have helped | [Where an LLM would have helped](#where-an-llm-would-have-helped) |
| What I noticed reviewing the catalog, and what I'd change | [Reviewing my own catalog](#what-i-noticed-reviewing-my-own-catalog-and-what-id-change) |
| The Excel catalog | [`out/jetson_catalog.xlsx`](out/jetson_catalog.xlsx) |
| Agent, demo queries, Demo Pack | [`agent/`](agent/), [`demo/agent_answers.md`](demo/agent_answers.md), [`demo/DEMO_PACK.pdf`](demo/DEMO_PACK.pdf) |

---

## How to run

Requires [uv](https://docs.astral.sh/uv/) (`brew install uv` or `pip install uv`). uv fetches Python 3.12+ if needed.

```bash
# 1. Put the datasheet PDFs in ./datasheets/ (not committed).
#    The zip already contains a datasheets/ folder.
unzip fde-datasheets.zip

# 2. Build the catalog: PDFs in, one Excel catalog out (+ CSV/JSON copies)
uv run jetson-catalog                      # --input datasheets --output out/jetson_catalog.xlsx

# 3. Measure accuracy against the independently labelled ground truth
uv run jetson-catalog-eval                 # writes out/eval_report.md

# 4. Tests (parsers, alternative layouts, accuracy gate)
uv run pytest

# 5. Export the agent's knowledge file (runs after the pipeline, not part of it)
uv run jetson-catalog-agent-pack           # writes agent/knowledge.md
```

`uv run` installs the dependencies on first use. The pipeline needs only `pdfplumber` and `openpyxl`; `pymupdf` and `pytest` are dev dependencies used by the tests.

---

## End-to-end workflow

```mermaid
flowchart LR
    subgraph P["Ingestion pipeline: deterministic, NO LLM"]
        direction TB
        A["20 datasheet PDFs"] --> R["<b>reader.py</b><br/>title = largest font<br/>summary = prose above table"]
        R --> T1["Strategy 1<br/>ruled tables (pdfplumber)"]
        R --> T2["Strategy 2<br/>word positions → columns"]
        R --> T3["Strategy 3 (fallback)<br/>'Label: value' lines"]
        T1 -. "cross-check:<br/>must agree row-for-row" .- T2
        T1 & T2 & T3 --> M["<b>schema.py</b><br/>attribute aliases → 96 columns"]
        M --> N["<b>normalize.py</b><br/>numbers, ranges, units<br/>°F→°C, kg→g, GFLOPS→TFLOPS"]
        R --> S["<b>summary_rules.py</b><br/>price, P/N, lifecycle, dGPU<br/>(fill gaps only)"]
        N & S --> AS["<b>assemble</b><br/>one value per cell<br/>table beats summary"]
        AS --> E["<b>enrich</b><br/>category, platform,<br/>module links, derived metrics"]
        E --> V["<b>validate.py</b><br/>summary vs table, cross-datasheet,<br/>bounds, contradictions, gaps"]
        V --> X["<b>writer.py</b><br/>jetson_catalog.xlsx<br/>+ CSV / JSON"]
    end
    X --> EV["<b>evaluate.py</b><br/>vs ground_truth.json<br/>→ accuracy report"]
    X --> K["<b>agent_pack.py</b><br/>knowledge.md<br/>(cited product cards)"]
    K --> AG["LLM agent<br/>system_prompt.md"]
    AG --> D["Demo queries<br/>+ Demo Pack + Looms"]
```

(A PNG copy of this diagram is at [`docs/workflow.png`](docs/workflow.png).)

Each value keeps its evidence through every stage as a `Fact`: the value, the
file, the page, the printed attribute and value, the method and its confidence.
That record ends up as a comment on the Excel cell and as a row in the Specs sheet.

```
src/jetson_catalog/
  reader.py         PDF → title, summary, raw rows (3 strategies + cross-check)
  schema.py         the catalog design: 96 columns + attribute alias rules
  normalize.py      value parsers and unit conversion
  summary_rules.py  narrow regexes for facts only in the summary paragraph
  pipeline.py       assemble, enrich, link systems to modules
  validate.py       QA checks
  writer.py         Excel workbook + CSV/JSON
  evaluate.py       accuracy vs ground truth
  agent_pack.py     catalog → Markdown knowledge file for the agent
tests/              parser tests, synthetic-layout tests, accuracy gate, ground_truth*.json
docs/datasheet-analysis.md   what is in the PDFs and which specs matter, and why
agent/              system prompt + knowledge file
demo/               demo queries, expected answers, recorded agent answers, Demo Pack
out/                the generated catalog (committed)
```

---

## Catalog format

**[`out/jetson_catalog.xlsx`](out/jetson_catalog.xlsx)** has six sheets.

| Sheet | Shape | Use it for |
|---|---|---|
| **About** | Notes | What's inside, legend, run stats |
| **Catalog** | 1 row per product × 96 columns | Filtering, sorting, comparing. The main table. |
| **Specs** | 1 row per extracted value (609) | Citations: datasheet, page, printed text, method, confidence |
| **Compatibility** | 1 row per kit/system | Which module each system runs, linked to that module's own row |
| **Dictionary** | 1 row per column | Meaning, unit, which categories it applies to, coverage (e.g. `5/5`) |
| **QA** | 1 row per finding | Conflicts, caveats, gaps, sorted by severity |

The same data is also written to `out/catalog.csv`, `out/specs.csv`, `out/qa.csv`
and `out/catalog.json`.

### Conventions in the Catalog sheet

- **One row per product (per datasheet).** The question being answered is "which
  product fits?", so the product is the unit of comparison.
- **Typed values with the unit in the column name:** `power_max_w`,
  `op_temp_min_c`, `memory_bw_gbps`. Every number is a real number in one
  canonical unit, so `ai_tops >= 100 and power_max_w <= 40` works directly in
  Excel or pandas. Yes/no specs are real booleans (TRUE/FALSE). Ranges are
  split into `_min` / `_max` columns. Header row 1
  shows the group (Identity, Performance, Power…) and row 2 the machine key, so
  read it with `pd.read_excel(..., header=1)`.
- **Blank means "not stated". It never means "No".** Cell colour shows why a
  cell is blank:
  - **grey**: the spec does not apply to this kind of product (USB ports on a SoM);
  - **yellow**: a key spec that applies but the datasheet doesn't give it (TOPS
    for Jetson Nano, form factor for Jetson Thor).
- **Provenance on every cell.** Hover over any cell to see its source file and
  page, the printed text and the method. The Specs sheet holds the same record
  in a form that can be filtered.
- **Specs that only some product lines have are kept apart.** Module thermal
  limits (`module_ttp_max_c`, `module_tj_max_c`) and system ambient
  temperatures (`op_temp_min_c` / `op_temp_max_c`) are separate columns. Base
  and Super-mode figures are separate too. AI metrics are not merged:
  `ai_tops`, `fp4_tflops`, `fp16_tflops` and `fp32_tflops` stay separate,
  together with `ai_perf_basis`, because they measure different things.
- **Each value records where it came from.** Normal text means it is from the
  spec table. Brown text means it is from the summary paragraph. Blue italic
  means it is derived (`ai_tops_peak`, `product_category`) or
  inherited (a system's GPU architecture taken from its module's datasheet,
  with that datasheet cited).
- **`caveats` column.** It copies the QA findings an agent must mention onto
  the product's row, for example "Neousys says 22 TOPS, the AGX Xavier 32GB
  datasheet says 32". The warning then travels with the data rather than living
  only in a QA report.

### Why this format

- **A wide typed table plus a long sheet of sourced values.** Neither is enough
  alone. The wide table is what humans and agents filter and compare on. The
  long sheet is what lets an answer cite "datasheet X, page 2". It also keeps
  any attribute that has no column, so nothing is lost when a new vendor uses a
  new label.
- **Separate columns rather than one "normalized" figure.** Merging INT8-sparse
  TOPS, INT8-dense TOPS and FP4 TFLOPS into a single "AI performance" number
  would make the catalog look tidy and the answers wrong. The prospect's
  engineers would catch that on the call.
- **The Compatibility sheet.** A common question is "which boxes take an Orin
  NX?". Answering it needs a join between systems and modules, so the link is
  stored explicitly, with its match type (`exact module` / `same family`) and
  the evidence.

---

## Accuracy

The ground truth covers **20 products × 89 fields**, in two files:
- `tests/ground_truth.json`: 52 core fields (identity, performance, memory, power, thermal, key I/O, mechanical).
- `tests/ground_truth_extra.json`: 39 more (yes/no I/O, counts, text fields, and the summary-only flags `dgpu_support`, `functional_safety`, `lifecycle_until_year`).

Two columns appear in both files, so the total is 89. Both files were labelled
by separate agent sessions that never saw this code. They read the PDFs with a
**different library** (PyMuPDF; the pipeline uses pdfplumber) and re-checked
samples of their labels against the PDFs. `evaluate.py` scores **every** field,
including the ones that should be blank, so inventing a value is penalized as
well as missing one.

```
Cell accuracy 100.0% on 1,775 cells: 565 correct values, 1,210 correctly blank,
0 wrong, 0 missed, 0 invented (+5 inherited values, reported separately)
```

**Scope, stated plainly:**
- **89 of the 96 catalog columns are scored.** The other 7 aren't extracted
  values: they are IDs and provenance (`product_id`, `source_file`,
  `source_pages`), derived values (`ai_tops_peak`, `caveats`), the verbatim
  `summary`, and `ai_perf_basis`, which is my own phrasing.
- **The field definitions are the catalog's conventions.** For example, the
  labeller was told "if there is no Power Envelope row, take 'up to N W' from
  the summary". So the score measures faithful extraction under this schema.
- **It says the pipeline extracts what the datasheets say**, not that the
  datasheets are right. The QA sheet covers that.
- `tests/test_accuracy.py` runs this check whenever the PDFs are present
  (`uv run pytest`). The PDFs aren't committed, so **CI on GitHub skips it**.
  CI runs the parser and synthetic-layout tests.

---

## Where the extraction fell short

- **Facts in the summary prose are only partly captured.** The narrow regexes
  get price, part numbers, lifecycle year, dGPU support and functional safety,
  but they were written for the phrasing in this set. These facts stay only in
  the verbatim `summary` column: IGX Orin 700's "dual 100Gb/s ConnectX-7, BMC",
  IGX Thor Dev Kit Mini's "5GbE RJ45, Wi-Fi 6E, safety MCU", Aetina's "HDMI 2.0,
  CAN FD, RS-232/422/485", and the Orin Nano Super Dev Kit's "compatible with
  all Orin NX/Orin Nano modules". The agent can still read them there, but
  they can't be filtered.
- **The basis behind TOPS is mostly unknown.** Of the 15 products with a TOPS
  figure, the precision (INT8) is known for 8, but sparse or dense is stated
  for only **3**. I fill `ai_perf_basis` from the summary only when its number
  exactly matches a table value. Every unknown is flagged in QA and in the
  row's `caveats`, rather than guessed. For the same reason I **dropped a
  `tops_per_watt` column**: it ranked Thor (basis not stated) above Orin (INT8
  sparse), which is a comparison the data can't support.
- **A module named without its own datasheet** (Aetina's Orin NX **8GB**) is
  linked by family to the Orin NX **16GB** row, and the link is labelled as a
  family match.
- **The dimension axes are not labelled** in the datasheets, so the columns are
  "Dimension 1/2/3" in printed order rather than W/D/H. AI Blox's third number
  is clearly its length.
- **List-like values stay as text.** Certifications, mounting and M.2 keys are
  comma strings, so "has EN50155?" is a substring search rather than a boolean
  filter.
- **Copy errors are flagged, not fixed.** The dev kits copy their module's form
  factor, and AI Blox copies its vibration rating into the shock rating. Fixing
  either would mean overriding the source.
- **The alias map was written from this set.** It includes some common
  synonyms from other vendors, but a new vendor's labels will need new aliases.
  Until then those values land in Specs as `(unmapped)` and appear in QA.

## Where the agent falls short

- **The filtering is done by the model.** The agent reads the catalog as text
  and checks the rows itself. That works for 20 products, but at 2,000 a model
  will miss rows. **Change:** give it a query tool over the catalog (SQL or
  pandas over `out/catalog.csv`), so filters are computed and the model only
  explains the results.
- **It can only be as good as the data.** Lifecycle is blank for 15 of 20
  products, and TOPS basis for 7 of 15, so it often has to say "not stated".
  **Change:** get the prospect's lifecycle list, and add an override layer for
  facts they confirm.
- **Its answers were graded by hand.** **Change:** run the 7 demo queries in
  `demo/demo_queries.md` as an automated regression test, scoring each answer
  against its expected answer.

## What would break if the datasheets came in a different layout

The tests in `tests/test_layouts.py` and `tests/test_normalize.py` generate PDFs
and values in formats this set doesn't use, to check this directly. Rows marked
*(tested)* have a test; the others are reasoned from how the reader works.

| Layout | Result |
|---|---|
| 2-column `Parameter / Value` table, **no ruling lines**, other labels and units (°F, kg, `9-36 VDC`, `10/100/1000`) | ✅ Works: the word-position strategy takes over and units are converted *(tested)* |
| No table at all: `Label: value` lines | ✅ Works through the free-text fallback (medium confidence, flagged in QA) *(tested)* |
| Unknown attribute labels | ✅ Kept in Specs as `(unmapped)` + QA info, not dropped *(tested)* |
| Other vendors' value wording (`15W / 30W / 50W`, `4x 1GbE`, `Not available`, `N/A`) | ✅ Parsed (tested). Anything ambiguous (`10GbE` under a count label, `M.2 2280 NVMe` as storage) is left blank and raised as a QA warning instead of stored wrong *(tested)*. |
| A table continued on a new page, header repeated or not | ✅ Handled; QA notes when columns are carried over *(tested)* |
| Category printed **once per group** (`Memory` on the first row only) | ✅ Following rows inherit it; wrapped labels are still joined *(tested)* |
| No `Device Type` row, summary says "system-on-module" | ✅ Classified as Module, not System *(tested)* |
| **One column per SKU** (8GB / 16GB side by side) | ❌ Breaks: the pipeline assumes one product per PDF (`xfail` test). It needs SKU-column detection that splits the PDF into several rows *(tested, expected failure)*. |
| **Scanned or image-only PDFs** | ❌ No text layer. Needs an OCR step (e.g. Tesseract) before the reader; still no LLM. |
| Specs only in **prose or bullets** ("Powered by an 8-core…") | ⚠️ Only the summary regexes apply; most values would be missed |
| **Two tables side by side** on one page | ⚠️ Not tested. pdfplumber should detect two ruled tables separately, but the word-position strategy assumes one set of columns per page, and the two strategies would disagree (flagged in QA) |
| A banner or logo text **larger than the title** | ⚠️ Wrong product name. The file-name fallback only triggers when no title is found or it is implausibly long (>12 words). |
| **Decimal commas** (`7,5–15 W`) or non-English labels | ❌ Not converted, because `1,500` is ambiguous without the document's locale. Decimal commas are detected and raised as a QA warning, so the wrong value is never silent *(tested)*. Non-English labels would land as `(unmapped)`. |

## Where an LLM would have helped

LLMs aren't allowed between the PDFs and the Excel file, so they belong
**around** the pipeline. Used there, the run stays deterministic and auditable:

1. **Writing rules, offline.** Give an LLM the unmapped attributes from QA and
   have it propose aliases and parsers for `schema.py`. A human reviews them
   with the accuracy diff before merging. Each new vendor then costs a review
   rather than an engineer-day.
2. **Extracting facts from prose, as suggestions.** Have an LLM read the
   summary paragraphs and propose candidate facts. Rules then validate their
   types, units and agreement with the table before anything reaches the
   catalog. This would recover the ConnectX-7, Wi-Fi 6E and "compatible with
   all Orin NX modules" facts above.
3. **Configuring new layouts.** Have an LLM classify an unfamiliar layout (SKU
   matrix, two-column page) and output a parser config that the deterministic
   reader then runs.
4. **Labelling ground truth.** This is how `tests/ground_truth.json` was made:
   a separate AI session labelled the fields and re-checked a sample against
   the PDFs. At scale, a person would review a sample of the labels.
5. **Explaining QA findings.** An LLM could turn the QA sheet into plain-English
   questions for the customer's applications engineers ("Is NRU-120S's 22 TOPS
   dense INT8, while the module's 32 is sparse?").
6. **At query time.** The agent itself reasons over the cited catalog.

---

## What I noticed reviewing my own catalog, and what I'd change

What I noticed:

- **An independent code review caught more.** After my own review, a
  separate review session probed the parsers with other vendors' wording. It
  found three problems: values parsed silently wrong ("Not available" read as
  Yes, `10GbE` read as 10 ports), IGX T5000's "optional" functional safety
  shown as plain Yes, and the reader merging rows when a category is printed
  once per group. All are fixed, with tests, and doubtful parses now go to QA
  instead of into a cell.
- **The Dictionary's coverage column caught a bug.** The first run showed
  `product_id` at **0/20**: the ID column was empty for every product. A
  coverage check on every column is cheap, and it found something the
  accuracy eval didn't score. It's fixed.
- **The catalog is wide and sparse.** There are 96 columns. For the 12
  modules, the ~40 I/O columns are grey, because modules don't have ports.
  Filtering in Excel or pandas isn't affected, but a person reading the
  sheet has to scroll past a lot of empty cells.
- **Ranking on `ai_tops` alone gives the wrong answer.** It puts IGX Orin 700
  (1,705, including its dGPU) first and leaves out Thor's FP4 figure. That's
  why `ai_perf_basis` and `caveats` exist, why the agent prompt has a
  "compare like with like" rule, and why I dropped `tops_per_watt`.
- **Systems don't repeat module specs.** Partner systems don't state CPU or
  CUDA cores. I chose to inherit only GPU architecture, which is safe at the
  family level. Inheriting cores from an exact-match module would be
  reasonable, but every row would then be a mix of two datasheets.
- **Lifecycle status is blank for 15 of 20 products.** The agent can't assume
  "Active". That is a question to ask the prospect.

What I'd change about the structure:

1. **Split into related tables:** `products`, `modules`, `product_module`
   (many-to-many, so a carrier that supports several modules gets several
   rows), and `skus`. Dev kits would then reference their module instead of
   copying its specs.
2. **Store precision and sparsity as their own columns** (`ai_precision`,
   `ai_sparse`) for each AI figure, instead of one text basis.
3. **Explode list fields into flag columns:** `cert_ce`, `cert_en50155`,
   `cert_mil_std_810g`, `mount_din_rail`, `m2_m_key`, …
4. **Add a "Selector" sheet with about 25 columns** for people (Sales,
   distributors). The full wide sheet stays for agents.
5. **Make the dimension axes explicit** where a datasheet labels them, and add
   a `volume_cm3` column for "smallest box" questions.

---

## Automating this for many companies

This exercise is a single run. For a thousand companies with thousands of
datasheets each, the plan would be:

1. **Intake.** Crawl the customer's doc portal and deduplicate by file hash.
   Detect scanned PDFs (send them to OCR) and new revisions (re-run them and
   diff the result).
2. **Group PDFs by layout.** Fingerprint each PDF by fonts, header words and
   table geometry. A vendor usually reuses a few templates across its whole
   portfolio, so this is **one parser config per template rather than per
   PDF**. All 20 PDFs here share one template.
3. **A shared schema with customer extensions.** Each product class (SoM,
   carrier, sensor, MCU, connector…) gets a core column set. The alias map is
   shared across customers, so each one onboarded makes the next one cheaper.
4. **LLM-assisted rule writing, with review.** Unmapped labels and failing
   values go to an LLM that proposes rule changes. Each change ships only with
   its accuracy diff.
5. **An eval gate for each customer.** Label 5–10% of the datasheets
   (LLM-drafted, human-checked). Every run reports accuracy and blocks on any
   regression, as `test_accuracy.py` does here.
6. **A QA queue routed to people.** Conflicts between datasheets go to the FDE
   or to the customer's applications engineers. Their answers are stored as
   overrides with their own provenance ("confirmed by J. Doe, 2026-12-10").
7. **Demo generation from the catalog.** Write queries automatically from the
   data: find filters that leave exactly one product, conflicts the agent
   should catch, and EOL parts with active replacements. That is how Q3, Q6
   and Q7 in the Demo Pack were chosen.

---

## The agent

- [`agent/system_prompt.md`](agent/system_prompt.md): its rules are to cite
  every spec, treat missing values as unknown, filter exactly with near misses,
  compare like with like, keep ambient and junction temperature separate,
  surface caveats and hand off out-of-scope questions.
- [`agent/knowledge.md`](agent/knowledge.md): the catalog as one product card
  per product, with a source on every value. It is generated by
  `agent_pack.py`.
- [`demo/demo_queries.md`](demo/demo_queries.md): 7 queries of different
  types, with the expected answers computed from the catalog.
- [`demo/agent_answers.md`](demo/agent_answers.md): the agent's recorded
  answers. They came from an isolated session that could read only the prompt
  and the knowledge file.
