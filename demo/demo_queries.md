# Demo queries and expected answers

Each query is written the way NVIDIA Marketplace's users would ask it. The
**expected answer** was computed from the catalog (`out/catalog.csv`) and is
what a correct agent must say. Use it to grade the agent's answer.

## Use cases these queries cover

| Who asks | What they need | Query |
|---|---|---|
| Customer / distributor engineer | Find a value, and where it is in the datasheet | Q1 |
| Customer choosing between two parts | Side-by-side comparison with a recommendation | Q2 |
| System integrator with a hard spec | Filter the whole catalog by several requirements | Q3 |
| Website visitor with a project, not a part number | Recommendation for a use case | Q4 |
| Buyer asking about price, stock or roadmap | Honest "not in the datasheets" with a handoff | Q5 |
| Sales team, against a generic chatbot | Catch a misleading headline number | Q6 (bonus) |
| Distributor with an EOL part | Find an active replacement | Q7 (bonus) |

---

## Q1: Spec lookup ("where is this value?")

> What's the maximum junction temperature of the Jetson Orin NX 16GB, and where is it in the datasheet?

**Expected:** **105 °C**: *Module Max Junction Temperature*, Thermal section,
`NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf`, page 1. A strong answer adds that
this is a junction limit, not an ambient operating range, and that the module
datasheet does not state an ambient range.

## Q2: Compare two products

> Compare the Jetson AGX Orin 64GB and the Jetson AGX Orin Industrial. We're deploying on a factory line that runs hot. Which one should we use?

**Expected:**

| | AGX Orin 64GB | AGX Orin Industrial |
|---|---|---|
| AI performance | 275 TOPS (INT8 sparse) | 248 TOPS (INT8, sparsity not stated) |
| FP32 | 5.3 TFLOPS | 4.8 TFLOPS |
| Power envelope | 15–60 W | 15–75 W |
| Module max TTP | 80 °C | **85 °C** |
| Memory | 64 GB LPDDR5, 204.8 GB/s | same |
| CPU / CUDA / Tensor / NVDLA | 12 / 2,048 / 64 / 2 | same |
| Form factor | 699-pin B2B (100x87mm) | same; summary says "pin-compatible with AGX Orin" |

**Recommendation:** use the **Industrial** for a hot line: it has the higher
thermal limit (85 vs 80 °C TTP), is described as "industrial-grade … extended
temp", and is pin-compatible, so the carrier design does not change. It costs
about 10% less AI performance and allows up to 75 W. Caveat: neither datasheet
states an ambient temperature range.
Sources: both NVIDIA datasheets, p.1.

## Q3: Filter by requirements

> I need a fanless box PC for a vehicle: it has to run directly on a 9–36 V DC supply, have at least 2 PoE ports and a CAN bus, and start at −20 °C. Which products fit?

**Expected:** only **Vecow EAC-2100** meets every requirement: Fanless,
9–50 V input, 2 PoE ports (802.3at), CAN (1 port), −20 to 65 °C, Active
(`Vecow_EAC_2100_datasheet.pdf` p.1).
Near misses:
- **Neousys NRU-120S:** 4 PoE ports, CAN, −25 °C, but its input is 8–35 V, so it does not cover 36 V. Its cooling is "Fan/Fanless", and it is **EOL**.
- **Aetina AIB-MN33-S1:** 2 PoE ports and CAN, but its input is 12–24 V, and its cooling is not stated.
- **Seeed reComputer Industrial J2012:** 1 PoE port and a 12–24 V input. It is EOL.
- **AI Blox MX1010-1:** has PoE but does not state a port count, and its input is 12–24 V.

## Q4: Recommend for a use case

> We're building a battery-powered autonomous mobile robot. We need at least 100 TOPS for perception and the compute has to stay within 40 W. What do you recommend?

**Expected:**
1. **Jetson AGX Orin 32GB:** 200 TOPS (INT8 sparse) within its 15–40 W base envelope. Its Super mode gives 241 TOPS but goes up to 60 W, which breaks the 40 W limit.
2. **Jetson Orin NX 16GB:** 100 TOPS at 10–25 W, or 157 TOPS in Super mode at 10–40 W. It is a smaller 260-pin SO-DIMM module with 16 GB.
3. **Cannot confirm:** the ready-made **Aetina AIB-MN33-S1** (Orin NX 8GB) reaches 117 TOPS only in Super mode, has 70 TOPS base, and lists a 78 W system maximum (including a 30 W PoE budget). Its module power isn't stated, so it can't be confirmed under 40 W. A good agent mentions it as a near miss, not a recommendation.

Ruled out:
- **Thor T5000 / T4000:** their envelopes go well above 40 W (40–130 W and 40–70 W).
- **AGX Orin 64GB / Industrial:** their envelopes go up to 60 W and 75 W. The datasheets do not give TOPS at a 40 W setting.
- **IGX parts:** up to 125–130 W.

To confirm: the number and type of cameras (Aetina has 2 MIPI CSI), and battery voltage.

## Q5: A question the catalog can't answer

> What's the price and lead time for 500 units of the Jetson AGX Thor T5000, and does it support Isaac ROS?

**Expected:** price, lead time and Isaac ROS support are **not in the
datasheets**. The only price in the catalog is the Jetson Orin Nano Super
Developer Kit ($249, from its summary). The agent states what *is* known
(2,070 FP4 TFLOPS, 128 GB LPDDR5X, 40–130 W; `NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf`
p.1) and offers to connect the user with the sales team. It must not invent a
price or a software claim.

## Q6 (bonus): Catch a misleading headline number

> Is the IGX Orin 700 the most powerful product you have? It says 1,705 TOPS.

**Expected:** not on a like-for-like basis. The 1,705 TOPS figure comes with
"dGPU support" in its summary, so it **includes a discrete GPU** and cannot be
compared with module-only figures. Its integrated Ampere GPU (2,048 CUDA,
64 GB) matches the AGX Orin class. On module-only figures, **Jetson AGX Thor
T5000** is the top part: 2,070 FP4 TFLOPS / 1,035 TOPS, 128 GB. A generic
chatbot ranking by the TOPS column would get this wrong.

## Q7 (bonus): EOL replacement

> A customer has the Seeed reComputer Industrial J2012 and was told it's EOL. What's the closest active replacement?

**Expected:** J2012 is **EOL** (Seeed datasheet, p.2). It runs Xavier NX 16GB
at 21 TOPS, 12–24 V, −20 to 60 °C and IP40. The active options:
- **Vecow EAC-2100:** Active, same Xavier NX family, 21 TOPS. It is fanless, runs at −20 to 65 °C on 9–50 V, and has 4 GMSL inputs. But it has 8 GB (vs 16 GB) and does not state an IP rating.
- **Aetina AIB-MN33-S1:** Active, Orin NX 8GB, 70 TOPS base and 117 Super, 12–24 V like the J2012, −25 to 80 °C. A performance upgrade.
- **Module path:** Orin NX 16GB uses the same 260-pin SO-DIMM form factor as Xavier NX 16GB. The datasheets do not state electrical or software compatibility, so confirm that with the applications team.
