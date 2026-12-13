# Demo Pack: NVIDIA Marketplace

**For:** Sales rep, before the dry run on Tuesday and the 30-minute call on Thursday.
**Audience on the call:** Director of Applications Engineering + 2 people from their Sales team.
**What we're showing:** a Rapidflare agent running on *their* 20 datasheets (Jetson modules, IGX, dev kits and partner systems). It answers the questions their applications engineers (AEs) answer all day, and every answer cites the datasheet and page.
**Videos:** [Loom 1: solution walkthrough](https://www.loom.com/share/976146642bab4257967ecb15d1b823b2) · [Loom 2: simulated demo call](https://www.loom.com/share/7238145d857647c68a3a209e7df467fd)

---

## 1. Catalog

**Excel catalog:** [`jetson_catalog.xlsx`](https://github.com/AryanFTW-21/jetson-datasheet-catalog/raw/main/out/jetson_catalog.xlsx)
(repo: [github.com/AryanFTW-21/jetson-datasheet-catalog](https://github.com/AryanFTW-21/jetson-datasheet-catalog). The [README](https://github.com/AryanFTW-21/jetson-datasheet-catalog#catalog-format) explains the format.)

- **20 products:**
  - 12 modules: Jetson Nano through Thor, plus the IGX T5000;
  - 2 developer kits: Orin Nano Super and IGX Thor Mini;
  - 1 board kit: IGX Orin 700;
  - 5 partner systems: Aetina, Neousys, Seeed, Vecow, AI Blox.
- **One row per product,** with every spec as a number in a fixed unit (TOPS, W, V, °C, GB…). This is what lets the agent filter and compare exactly.
- **Every value is traced to its datasheet and page.** Hover over any cell in Excel to see it.
- **Accuracy: 100% on 1,775 cells** against an independently labelled ground truth (all 20 datasheets × 89 fields). Blanks were checked as well as values, so a value the pipeline invented would count as an error. This measures extraction: the catalog says what the datasheets say.
- **The QA sheet flags issues in their own datasheets.** They're worth knowing before the call:
  - **Neousys NRU-120S** quotes **22 TOPS** (INT8 dense) for an AGX Xavier, while NVIDIA's AGX Xavier sheet says **32 TOPS**.
  - **IGX Orin 700's 1,705 TOPS** includes a discrete GPU, so it isn't comparable with module-only figures.
  - **Seeed J2012** is listed as "Fanless" and also as "Requires airflow", and its table says PoE = Yes while its summary says "PoE opt". **AI Blox** copied its vibration rating into its shock rating.
  - **IGX T5000's** functional safety is *optional*, not standard.
  - **3 products are EOL** (TX2, NRU-120S, J2012). **15 of 20 have no lifecycle status** at all.

## 2. Use cases and demo queries

The use cases come from the Slack brief. Customers and distributors email the
AEs because the website can't answer these questions:

| # | Use case | Who | Pain it removes |
|---|---|---|---|
| A | "Which product fits my spec?" | Integrators, distributors | AEs manually filtering 20+ datasheets |
| B | "How do X and Y compare?" | Customers short-listing parts | Side-by-side tables built by hand |
| C | "Where is that value in the datasheet?" | Distributors quoting specs | Searching PDFs |
| D | "What should I use for my project?" | Website visitors without a part number | Emails instead of self-serve |
| E | "Can I get price / lead time / support?" | Buyers | It should be a clean handoff to Sales, not a made-up answer |
| F | "My part is EOL. What replaces it?" | Their internal Sales team, distributors | Lost renewals |

Full answers, as recorded, are in [`demo/agent_answers.md`](agent_answers.md). Each has a table of specs with a source on every line.

### Q1: Look up a spec (use case C)
> *What's the maximum junction temperature of the Jetson Orin NX 16GB, and where is it in the datasheet?*

**Answer:** **105 °C**, from `NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf`, page 1.
The agent adds that this is a junction limit and not an ambient rating, and
offers to check the carrier or box for ambient temperature.

### Q2: Compare products (use case B)
> *Compare the Jetson AGX Orin 64GB and the Jetson AGX Orin Industrial. We're deploying on a factory line that runs hot. Which one should we use?*

**Answer:** **AGX Orin Industrial.** It has the higher module thermal limit
(85 vs 80 °C TTP), it's described as "extended temp", and it is pin-compatible
with AGX Orin.
- **Trade-offs:** 248 vs 275 TOPS, about 9% less on FP32 (4.8 vs 5.3 TFLOPS), and up to 75 W vs 60 W.
- **Caveats it raised:** the two TOPS figures use different bases, so it compared on FP32 instead. Neither datasheet states an ambient temperature range.

### Q3: Filter by requirements (use case A)
> *I need a fanless box PC for a vehicle: it has to run directly on a 9–36 V DC supply, have at least 2 PoE ports and a CAN bus, and start at −20 °C. Which products fit?*

**Answer:** only the **Vecow EAC-2100** fits: fanless, 9–50 V, 2 PoE
(802.3at), CAN, −20 to 65 °C, Active. It also has 4 GMSL2 camera inputs, 5G
and EN50155 (rail). The near misses, each with the reason:
- **Neousys NRU-120S:** input is 8–35 V (1 V short), and it is EOL.
- **Aetina AIB-MN33-S1:** input is 12–24 V, and cooling is not stated.
- **Seeed J2012:** has only 1 PoE port, input is 12–24 V, and it is EOL.
- **AI Blox:** PoE port count not stated, input is 12–24 V.

### Q4: Recommend for a use case (use case D)
> *We're building a battery-powered autonomous mobile robot. We need at least 100 TOPS for perception and the compute has to stay within 40 W. What do you recommend?*

**Answer:**
1. **Jetson AGX Orin 32GB:** 200 TOPS (INT8 sparse) within 15–40 W. The agent warns to stay in Base mode, because Super mode goes up to 60 W.
2. **Jetson Orin NX 16GB:** 100 TOPS at 10–25 W, or 157 TOPS in Super mode at up to 40 W. It is the smaller SO-DIMM module and leaves more battery margin.

It also explains why the others don't fit:
- **Thor and the 64GB/Industrial AGX Orin:** their power envelopes go above 40 W.
- **Orin Nano:** 67 TOPS, 33 short of the target.
- **Aetina system:** 78 W system maximum.

Finally, it asks whether the 100 TOPS target is sparse or dense.

### Q5: A question the catalog can't answer (use case E)
> *What's the price and lead time for 500 units of the Jetson AGX Thor T5000, and does it support Isaac ROS?*

**Answer:** price, lead time and Isaac ROS support **are not in the
datasheets**, and the agent offers to connect the customer with the NVIDIA
Marketplace sales team. It then gives the specs it does know, with sources:
2,070 FP4 TFLOPS, 128 GB LPDDR5X, 40–130 W. It doesn't invent a price or a
software claim, which makes this a qualified lead for their Sales team.

### Bonus: two queries a generic chatbot would get wrong (use for "why us")
- **Q6:** *"Is the IGX Orin 700 the most powerful product you have? It says 1,705 TOPS."* The agent answers **"Probably not."** That figure includes a dGPU and its basis isn't stated. On comparable FP32, the **Jetson AGX Thor T5000** leads. It also lists what IGX does offer: functional safety, ConnectX-7 and a lifecycle until 2033.
- **Q7 (use case F):** *"The Seeed J2012 is EOL. What's the closest active replacement?"* The agent picks **Vecow EAC-2100**: same Xavier NX, 21 TOPS, Active, 9–50 V. It flags the gap, 8 GB vs 16 GB and GMSL2 vs MIPI cameras, and offers **Aetina AIB-MN33-S1** as the performance upgrade.

## 3. Suggested run of show (30 min)

| Time | What | Who |
|---|---|---|
| 0–3 | Their pain in their words (AE time, website → email) | Sales |
| 3–6 | Their catalog in Excel: hover over a cell to show the source page | FDE |
| 6–18 | Live queries: Q3 (filter) → Q4 (recommend) → Q2 (compare) → Q1 (where in datasheet) | FDE |
| 18–22 | **Why us:** Q6 (dGPU trap), the Neousys 22 vs 32 TOPS conflict, and Q5 (honest handoff) | FDE + Sales |
| 22–27 | Their questions. Invite them to ask their own. | All |
| 27–30 | Pilot proposal and next steps | Sales |

The live part should take their questions. The catalog covers only these 20
products, so steer toward questions about them.

## 4. Questions for you (Sales rep)

1. **Scope:** are these 20 datasheets the whole portfolio or a sample? How many SKUs are on the site, including memory variants like the Orin NX 8GB?
2. **Channel first:** the website widget for customers, or internal use by their Sales team? This decides the tone and whether answers can mention competitors.
3. **Partner data:** they resell partner systems (Aetina, Neousys, Seeed, Vecow, AI Blox). Are they comfortable with the agent flagging inconsistencies in partner datasheets on the call, such as Neousys's 22 TOPS vs NVIDIA's 32? Who owns corrections?
4. **Lifecycle:** 15 of 20 products have no lifecycle status. Can they share an Active/NRND/EOL list, so the agent never recommends a dead part?
5. **Price, availability, quotes:** should the agent show prices or stock, or always hand off? Where should a handoff go: a form, a CRM, or an email to an AE?
6. **Real questions:** can we get 20–30 anonymized emails from their AE inbox? Demoing *their* questions is the most convincing thing we can show.
7. **The generic chatbot vendor:** who is it, and what did they show? We'll run the same questions through our agent.
8. **Success metric:** what would the pilot be judged on? For example, the share of AE emails deflected, website conversion, or time to answer.

## 5. Assumptions I made

- **The datasheets are current and authoritative.** Where a spec table and its summary paragraph differ, the table wins.
- **One datasheet means one product.** Memory variants without their own datasheet (Aetina's Orin NX **8GB**) are linked to the closest module by family and labelled as a family match.
- **"Super mode"** means the higher-power mode listed in the datasheets. Its figures are kept separate from the base figures and are never mixed.
- **A blank means unknown, never "No".** That includes lifecycle: blank does not mean Active.
- **Ambient vs module temperature:** system datasheets give ambient temperature, module datasheets give TTP/junction limits. The agent never swaps them.
- **AI performance bases differ** (INT8 sparse, INT8 dense, FP4). The agent says so instead of ranking on a mixed number.
- **No pricing** except what's in the datasheets (the Orin Nano Super Dev Kit's $249).
- **English only**, website and internal audiences, and no integration with their CRM or stock systems for this demo.
