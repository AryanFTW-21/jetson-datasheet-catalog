# Datasheet analysis

Notes from reading all 20 PDFs in `fde-datasheets.zip` before writing any code.

## What is in the set

| Group | Count | Products |
|---|---|---|
| Jetson modules (SoM) | 11 | Jetson Nano, TX2, Xavier NX 16GB, AGX Xavier 32GB, Orin Nano 8GB, Orin NX 16GB, AGX Orin 32GB, AGX Orin 64GB, AGX Orin Industrial, T4000, AGX Thor T5000 |
| IGX (industrial / medical, functional safety) | 3 | IGX Orin 700 (board kit), IGX T5000 (SoM), IGX Thor Developer Kit Mini |
| NVIDIA developer kits | 1 | Jetson Orin Nano Super Developer Kit |
| Partner edge systems | 5 | AI Blox Blox MX1010-1, Aetina AIB-MN33-S1, Neousys NRU-120S, Seeed reComputer Industrial J2012, Vecow EAC-2100 |

The set covers five GPU generations: Maxwell, Pascal, Volta, Ampere and Blackwell. Lifecycle status ranges from EOL (TX2, NRU-120S, J2012) to Active.

## Layout

Every PDF follows the same generated template:

1. A title (20 pt bold), which is the product name.
2. A one-paragraph summary (10 pt).
3. A **Specifications** table with three columns: `Spec type | Attribute | Value`.
   Partner systems continue the table on page 2 and repeat the header there.

The table holds **77 distinct attributes**, but no product uses all of them.
Modules use about 17 to 21 attributes (compute, memory, power envelope, form
factor). Partner systems use about 50 (I/O counts, input voltage, ambient
temperature, ruggedness, certifications, connectivity).
**Specs only apply to some product lines**, as the brief warns.

## Which information matters, and why

The users are customers on the website and distributors emailing the
applications engineers. Their questions fall into three kinds: *which product
fits my spec*, *how do A and B compare*, and *where in the datasheet is this
value*. So I picked attributes that are used as filters or in comparisons:

| Priority | Attributes | Why |
|---|---|---|
| **Must have, as numbers** | AI TOPS (base and Super), FP4 / FP32 TFLOPS, memory GB, memory bandwidth, CPU / CUDA / Tensor cores, power envelope min/max (W), input voltage min/max (V), operating temperature min/max (°C), module TTP / junction temperature | These are the first filters in a design: "≥ 100 TOPS under 25 W", "works at −25 °C". They have to be numbers so the agent can filter and sort instead of reading text. |
| **Must have, for selection** | Product type (module / dev kit / board kit / system), platform (Jetson / IGX), module family, supported compute module, GPU architecture, lifecycle status, form factor | They decide which products can be compared at all, and they stop the agent from recommending EOL parts or mixing up a SoM with a full box. |
| **Systems only** | Ethernet ports and max speed, PoE ports / standard / budget, USB, MIPI and GMSL camera inputs, CAN, serial, DIO, M.2 / mPCIe / PCIe, HDMI / DP, SIM, Wi-Fi, cellular, onboard storage, cooling, IP rating, mounting, weight, dimensions | These answer the integrator's questions: "4 cameras, 2 PoE, fanless, DIN rail". |
| **Kept as text** | Certifications, shock / vibration, humidity, SDK (JetPack) version, temperature conditions, application domains | They need exact wording rather than numbers. Certifications stay as the printed comma-separated list; turning them into one yes/no column each is on the change list. |
| **Low value for the agent** | Marketplace listing, partner program | Nearly the same for every product. They are kept as columns at the end of the catalog (Compliance & software group), so they are there if asked, but they never drive filtering. |

## What I noticed

These details shape both the pipeline and how the agent should behave on the call.

1. **Some facts appear only in the summary paragraph**, outside the table:
   the Orin Nano Super Dev Kit price ($249), IGX part numbers, IGX Orin 700's
   125 W power and 10-year lifecycle (until 2033), the IGX T5000 / Jetson T5000
   pin-compatibility, and "no dGPU support (use IGX T7000)". A parser that only
   reads the table loses them.
2. **The AI performance metrics measure different things.** Orin is rated in
   INT8 TOPS (sparse), Thor in FP4 TFLOPS (sparse), and Nano / TX2 only in FP16
   GFLOPS (summary only). Only 2 of 20 products state the "AI Performance
   Basis". So comparing "2070 vs 275" directly is misleading, and the catalog
   keeps each metric in its own column.
3. **IGX Orin 700 lists 1,705 TOPS.** That figure is *with* a discrete GPU; the
   summary says "up to 1705 TOPS" and "dGPU support". The table gives no
   caveat. If a customer filtered on TOPS without knowing this, they would get a
   wrong recommendation.
4. **Two datasheets disagree with each other.** Neousys NRU-120S (AGX Xavier
   32GB) lists **22 TOPS, INT8 dense**, while the AGX Xavier 32GB module sheet
   lists **32 TOPS**. Both can be right (dense vs. sparse/marketing), but the
   agent should flag the difference rather than pick one.
5. **Module specs are copied onto kit rows.** The Orin Nano Super Dev Kit and
   IGX Thor Dev Kit Mini list the *module* form factor ("260-pin SO-DIMM",
   "699-pin B2B") even though they are complete kits.
6. **Values are missing that the product obviously has.** AI Blox (Jetson Nano)
   has no memory or TOPS. Jetson T4000 / AGX Thor T5000 have no form factor.
   Vecow lists a module family but not the exact module. NVIDIA datasheets have
   no `Manufacturer` row. **A missing value means unknown, not "no"**, and the
   catalog keeps it blank.
7. **A likely copy-paste error:** AI Blox's *Shock Rating* is
   "EN 60068-2-6/EN 60068-2-27", identical to its vibration rating
   (60068-2-6 is a vibration test).
8. **Some values contradict each other:** Seeed J2012 is "Fanless" but its
   operating condition says "Requires airflow". Aetina's 78 W max power is
   above its module's 40 W Super envelope (it probably includes the 30 W PoE
   budget).
9. **Ambient and module temperatures are different things.** Systems give
   device ambient temperature (−25 to 80 °C); modules give TTP or junction
   limits (80 to 115 °C). They are separate columns so the agent never answers
   "works at 85 °C" from a junction limit.
10. **Formatting quirks the parser must handle:** thousands separators
    (`1,705`, `2,700 g`), en-dash ranges (`12–24 V`, `7.5–15 W`), `×`
    dimensions, `°C`, `1GbE`/`25GbE`, cells that wrap onto two lines
    (`Max AI Performance, Super mode\n(TOPS)`), and tables that continue onto
    the next page with the header repeated.
