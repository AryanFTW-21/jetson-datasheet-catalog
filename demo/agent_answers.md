# Agent answers (recorded run)
Agent: system prompt `agent/system_prompt.md` + knowledge file `agent/knowledge.md` (generated from the catalog). Run in an isolated agent session that had access to no other files.

## Q1: Spec lookup
**User:** What's the maximum junction temperature of the Jetson Orin NX 16GB, and where is it in the datasheet?

**Agent:**
The Jetson Orin NX 16GB has a maximum junction temperature of **105 °C**. It's on page 1 of the module datasheet (Datasheet: `NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf`, p.1).

| Spec | Value | Source |
|---|---|---|
| Module max junction temp | 105 °C | (Datasheet: `NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf`, p.1) |
| Module max TTP temp | datasheet does not state this | |
| Ambient operating range | not applicable: this is a module limit; ambient depends on the carrier and thermal solution | |

This is a silicon junction limit. It is not an ambient rating. If you need the ambient range for a finished system, give me the carrier/box you're considering.

**Sources:** `NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf`, p.1

## Q2: Compare
**User:** Compare the Jetson AGX Orin 64GB and the Jetson AGX Orin Industrial. We're deploying on a factory line that runs hot. Which one should we use?

**Agent:**
For a hot factory line, use the **Jetson AGX Orin Industrial**. Its module thermal limit (TTP) is 85 °C versus 80 °C for the AGX Orin 64GB, and its datasheet describes it as "extended temp" and pin-compatible with AGX Orin. The trade-off is slightly lower peak compute and a higher maximum power.

| Spec | AGX Orin 64GB | AGX Orin Industrial |
|---|---|---|
| Module max TTP temp | 80 °C (Datasheet: `NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf`, p.1) | **85 °C** (Datasheet: `NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf`, p.1) |
| AI performance | 275 TOPS, INT8 **sparse** (p.1) | 248 TOPS, INT8, **sparsity not stated** (p.1) |
| FP32 | 5.3 TFLOPS (p.1) | 4.8 TFLOPS (p.1) |
| Power envelope | 15–60 W (p.1) | 15–75 W (p.1) |
| Memory | 64 GB LPDDR5, 204.8 GB/s (p.1) | 64 GB LPDDR5, 204.8 GB/s (p.1) |
| GPU / CPU | 2048 CUDA + 64 Tensor, 12 CPU cores, 2 NVDLA (p.1) | 2048 CUDA + 64 Tensor, 12 CPU cores, 2 NVDLA (p.1) |
| Connector | 699-pin B2B (100x87mm) (p.1) | 699-pin B2B (100x87mm) (p.1) |

Notes:
- **The TOPS figures use different bases.** 275 is INT8 sparse, while the 248 figure doesn't say whether it is sparse. FP32 (5.3 vs 4.8 TFLOPS) is the like-for-like comparison: the Industrial module has about 9% less compute.
- **Ambient temperature is not stated for either module.** The figures above are module TTP limits. The ambient temperature your line can tolerate depends on the carrier board, enclosure and heatsink. Confirm it with the system vendor.
- Neither datasheet states shock/vibration ratings or lifecycle dates.
- Plan the thermal and power design for up to 75 W on the Industrial module.

**Sources:** `NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf`, p.1; `NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf`, p.1

## Q3: Filter
**User:** I need a fanless box PC for a vehicle: it has to run directly on a 9–36 V DC supply, have at least 2 PoE ports and a CAN bus, and start at −20 °C. Which products fit?

**Agent:**
One product meets every requirement: the **Vecow EAC-2100**. It is active, fanless, accepts 9–50 V DC, has 2 PoE ports and CAN, and is rated down to −20 °C ambient.

| Requirement | Vecow EAC-2100 | Source |
|---|---|---|
| Fanless | Fanless | (Datasheet: `Vecow_EAC_2100_datasheet.pdf`, p.1) |
| DC input covers 9–36 V | 9–50 V | (Datasheet: `Vecow_EAC_2100_datasheet.pdf`, p.1) |
| ≥2 PoE ports | 2 PoE (802.3at), 4 GbE total | (Datasheet: `Vecow_EAC_2100_datasheet.pdf`, p.1) |
| CAN bus | Yes, 1 port | (Datasheet: `Vecow_EAC_2100_datasheet.pdf`, p.1) |
| Operates at −20 °C | −20 to 65 °C ambient (depends on power mode) | (Datasheet: `Vecow_EAC_2100_datasheet.pdf`, p.1) |
| Lifecycle | Active | (Datasheet: `Vecow_EAC_2100_datasheet.pdf`, p.1) |

Other useful points for a vehicle: 4 GMSL2 camera inputs, 5G, MIL-STD-810G shock/vibration, EN50155 (Datasheet: `Vecow_EAC_2100_datasheet.pdf`, p.1–2). The compute is Jetson Xavier NX class, 21 TOPS (precision/sparsity not stated) and 8 GB memory (p.1–2).

**Near misses:**
- **Neousys NRU-120S:** DC input is 8–35 V, so it falls **1 V short** of 36 V. Cooling is listed as "Fan/Fanless". It is also **EOL**, so I would not use it for a new design (Datasheet: `Neousys_NRU_120S_datasheet.pdf`, p.1–2).
- **Aetina AIB-MN33-S1:** DC input is 12–24 V. That is **3 V too high** at the low end and **12 V short** at the high end. It has 2 PoE, CAN and a −25 °C rating, but the datasheet does not state the cooling type, so I can't confirm it is fanless (Datasheet: `Aetina_AIB_MN33_S1_datasheet.pdf`, p.1).
- **Seeed reComputer Industrial J2012:** DC input is 12–24 V, which fails the same way. It has only **1 PoE port** (one short). It is **EOL**. Its datasheet lists it as fanless but also says it "requires airflow" (Datasheet: `Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf`, p.1–2).
- **AI Blox MX1010-1:** DC input is 12–24 V, which fails. It supports PoE, but the datasheet doesn't state the port count, so I can't confirm 2 ports (Datasheet: `AI_Blox_Blox_MX1010_1_datasheet.pdf`, p.1).

The modules, the developer kits and the IGX Orin 700 board kit are not box PCs, and their datasheets do not state DC input range, PoE or CAN. The Orin Nano Super Developer Kit is also rated only from 0 °C (Datasheet: `NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf`, p.1).

**Sources:** `Vecow_EAC_2100_datasheet.pdf`, p.1–2; `Neousys_NRU_120S_datasheet.pdf`, p.1–2; `Aetina_AIB_MN33_S1_datasheet.pdf`, p.1; `Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf`, p.1–2; `AI_Blox_Blox_MX1010_1_datasheet.pdf`, p.1; `NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf`, p.1

## Q4: Recommend
**User:** We're building a battery-powered autonomous mobile robot. We need at least 100 TOPS for perception and the compute has to stay within 40 W. What do you recommend?

**Agent:**
Two modules clearly meet both limits: the **Jetson AGX Orin 32GB**, which has the most compute within 40 W, and the **Jetson Orin NX 16GB**, which is the most power-efficient option. Is your 100 TOPS target INT8 sparse or dense? The two datasheets quote TOPS on different bases.

| | Jetson AGX Orin 32GB | Jetson Orin NX 16GB |
|---|---|---|
| TOPS within 40 W | 200 TOPS, INT8 sparse, Base mode, 15–40 W envelope (Datasheet: `NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf`, p.1) | 100 TOPS at a 10–25 W envelope; 157 TOPS in Super mode, 10–40 W; sparsity not stated (Datasheet: `NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf`, p.1) |
| FP32 (comparable) | 3.8 TFLOPS (p.1) | 1.88 TFLOPS; 2.4 TFLOPS Super (p.1) |
| Memory | 32 GB LPDDR5, 204.8 GB/s (p.1) | 16 GB LPDDR5, 102 GB/s (p.1) |
| Form factor | 699-pin B2B (100x87mm) (p.1) | 260-pin SO-DIMM (69.6x45mm) (p.1) |

- **AGX Orin 32GB:** pick this for the most perception headroom within 40 W and twice the memory. The trade-offs are a larger module and a 15 W minimum envelope. Stay in Base mode, because Super mode goes up to 60 W (p.1).
- **Orin NX 16GB:** pick this for longer battery life. It meets 100 TOPS at a 25 W envelope and leaves margin for sensors and motors. It is also smaller. The trade-off is that 100 TOPS is exactly at your minimum unless you run Super mode at up to 40 W.

**Near misses / cannot confirm:**
- **Jetson T4000** (600 TOPS, 40–70 W) and **Jetson AGX Thor T5000** (1035 TOPS, 40–130 W): their minimum envelope is exactly 40 W. The datasheets don't state TOPS at 40 W or the TOPS basis, so I can't confirm 100 TOPS at your limit (Datasheet: `NVIDIA_Jetson_T4000_datasheet.pdf`, p.1; `NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf`, p.1).
- **AGX Orin 64GB** (275 TOPS sparse, 15–60 W) and **AGX Orin Industrial** (248 TOPS, 15–75 W): their maximum envelope exceeds 40 W, and TOPS at 40 W is not stated (Datasheet: `NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf`, p.1; `NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf`, p.1).
- **Aetina AIB-MN33-S1:** this ready-made system reaches 117 TOPS in Super mode, but its maximum system power is 78 W (including 30 W of PoE). Module power for its Orin NX 8GB is not stated, so I can't confirm 40 W (Datasheet: `Aetina_AIB_MN33_S1_datasheet.pdf`, p.1–2).
- **Orin Nano 8GB / Orin Nano Super Dev Kit** (67 TOPS max): these fall **33 TOPS short**. The Xavier-based modules and systems (21–32 TOPS) fall short by more. **IGX Orin 700** is listed at 125 W without a dGPU, which fails the power limit. IGX T5000, the IGX Thor Dev Kit Mini, Jetson Nano and Jetson TX2 have no TOPS figure in their datasheets, and TX2 is EOL.

To confirm with the team: TOPS per power mode, carrier/system power on top of the module, and the robot's ambient temperature. Module datasheets give only junction/TTP limits.

**Sources:** `NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf`, p.1; `NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf`, p.1; `NVIDIA_Jetson_T4000_datasheet.pdf`, p.1; `NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf`, p.1; `NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf`, p.1; `NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf`, p.1; `Aetina_AIB_MN33_S1_datasheet.pdf`, p.1–2

## Q5: Out of scope
**User:** What's the price and lead time for 500 units of the Jetson AGX Thor T5000, and does it support Isaac ROS?

**Agent:**
The datasheet doesn't cover price, lead time, volume availability or software support such as Isaac ROS. The NVIDIA Marketplace sales team can quote 500 units and confirm software support, and I can connect you with them.

Here is what the datasheet does state:

| Spec | Value | Source |
|---|---|---|
| AI performance | 1035 TOPS (precision/sparsity not stated) | (Datasheet: `NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf`, p.1) |
| FP4 AI performance | 2070 TFLOPS | (Datasheet: `NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf`, p.1) |
| FP32 | 8.064 TFLOPS | (Datasheet: `NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf`, p.1) |
| CPU / GPU | 14 CPU cores, 2560 CUDA cores, Blackwell | (Datasheet: `NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf`, p.1) |
| Memory | 128 GB LPDDR5X, 273 GB/s | (Datasheet: `NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf`, p.1) |
| Power envelope | 40–130 W | (Datasheet: `NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf`, p.1) |
| Thermal limits | 80 °C TTP, 115 °C junction | (Datasheet: `NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf`, p.1) |

The datasheet does not state the price, lead time, lifecycle status, JetPack version or Isaac ROS support.

**Sources:** `NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf`, p.1

## Q6: Misleading number
**User:** Is the IGX Orin 700 the most powerful product you have? It says 1,705 TOPS.

**Agent:**
Probably not. The 1,705 TOPS figure most likely includes an optional discrete GPU, and its precision/sparsity is not stated, so it can't be ranked against module-only figures. Without the dGPU, the IGX Orin 700 has the same Orin GPU configuration as the AGX Orin 64GB. On the comparable FP32 metric, the **Jetson AGX Thor T5000** is the most powerful product in the catalog.

| Product | Headline figure (basis) | FP32 | Source |
|---|---|---|---|
| IGX Orin 700 | 1705 TOPS (basis not stated; board kit with dGPU support) | not stated | (Datasheet: `NVIDIA_IGX_Orin_700_datasheet.pdf`, p.1) |
| Jetson AGX Orin 64GB | 275 TOPS (INT8 sparse) | 5.3 TFLOPS | (Datasheet: `NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf`, p.1) |
| Jetson AGX Thor T5000 | 1035 TOPS (basis not stated); 2070 FP4 TFLOPS | **8.064 TFLOPS** | (Datasheet: `NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf`, p.1) |
| IGX T5000 / IGX Thor Dev Kit Mini | 2070 FP4 TFLOPS (sparse) | not stated | (Datasheet: `NVIDIA_IGX_T5000_datasheet.pdf`, p.1; `NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf`, p.1) |

- The IGX Orin 700's own GPU has 2048 CUDA cores, 64 Tensor cores and 12 CPU cores, with 64 GB LPDDR5 (ECC). Its maximum power is 125 W without a dGPU (Datasheet: `NVIDIA_IGX_Orin_700_datasheet.pdf`, p.1). The AGX Orin 64GB has the same 2048 CUDA / 64 Tensor / 12 CPU configuration (Datasheet: `NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf`, p.1).
- The datasheet doesn't name the dGPU model or say how the 1,705 figure is split between it and the Orin.
- The IGX Orin 700 does offer things Thor modules don't list: dGPU support, functional safety, dual 100 Gb/s ConnectX-7, a BMC, and a lifecycle until 2033 (Datasheet: `NVIDIA_IGX_Orin_700_datasheet.pdf`, p.1).

**Sources:** `NVIDIA_IGX_Orin_700_datasheet.pdf`, p.1; `NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf`, p.1; `NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf`, p.1; `NVIDIA_IGX_T5000_datasheet.pdf`, p.1; `NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf`, p.1

## Q7: EOL replacement
**User:** A customer has the Seeed reComputer Industrial J2012 and was told it's EOL. What's the closest active replacement?

**Agent:**
The J2012 is EOL (Datasheet: `Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf`, p.2). The closest active like-for-like replacement is the **Vecow EAC-2100**, which uses the same Jetson Xavier NX family at the same 21 TOPS. Its main gap is memory: 8 GB versus 16 GB. If the customer needs 16 GB or MIPI cameras, look at the **Aetina AIB-MN33-S1** instead. It is Orin NX based and active, but it also has 8 GB.

| Spec | J2012 (EOL) | **Vecow EAC-2100** (Active) | Aetina AIB-MN33-S1 (Active) |
|---|---|---|---|
| Module | Xavier NX 16GB | Xavier NX (variant not stated) | Orin NX 8GB |
| AI perf. | 21 TOPS | 21 TOPS | 70 TOPS / 117 Super |
| FP32 | 0.845 TFLOPS | 0.845 TFLOPS | 1.56 / 2.4 Super TFLOPS |
| Memory | 16 GB | **8 GB** | **8 GB** |
| DC input | 12–24 V | 9–50 V | 12–24 V |
| Ambient temp | −20 to 60 °C | −20 to 65 °C | −25 to 80 °C (depends on power mode) |
| Ethernet / PoE | 2 / 1 | 4 / 2 | 3 / 2 |
| CAN / serial | 1 / 1 | 1 / 2 | 1 / 1 |
| Cameras | 2 MIPI CSI | 4 GMSL2 (MIPI not stated) | 2 MIPI CSI |
| Cooling | Fanless (but "requires airflow") | Fanless | not stated |
| JetPack | 5.1.3 | not stated | 6.2 |

All TOPS figures in this table have precision/sparsity not stated. Sources: J2012 from `Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf`, p.1–2. EAC-2100 from `Vecow_EAC_2100_datasheet.pdf`, p.1–2. AIB-MN33-S1 from `Aetina_AIB_MN33_S1_datasheet.pdf`, p.1–2.

- **EAC-2100:** it has the same compute and a wider DC input, and it adds PoE and LAN ports. The customer would need to check that 8 GB is enough and that GMSL2 works in place of MIPI CSI cameras. IP rating and Wi-Fi are not stated; the J2012 has IP40 and Wi-Fi.
- **AIB-MN33-S1:** it has the same 12–24 V input and MIPI CSI cameras, more compute, and a wider temperature range. The trade-offs are 8 GB of memory, a 78 W maximum system power, and a move from JetPack 5.1.3 to 6.2. The datasheet doesn't state its cooling or IP rating.
- Don't suggest the Neousys NRU-120S, because it is also EOL (Datasheet: `Neousys_NRU_120S_datasheet.pdf`, p.2).
- No active system in the catalog matches the J2012's 16 GB memory. Ask the sales team whether a 16 GB variant of either system exists, since the datasheets don't state one.

**Sources:** `Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf`, p.1–2; `Vecow_EAC_2100_datasheet.pdf`, p.1–2; `Aetina_AIB_MN33_S1_datasheet.pdf`, p.1–2; `Neousys_NRU_120S_datasheet.pdf`, p.2

---

## Grading (added after the run, by the FDE)

Each answer was compared with the expected answer in `demo_queries.md`. The
recorded answers above are left unedited.

| Query | Result | Notes |
|---|---|---|
| Q1 | ✅ | Correct value and page; it separated the junction limit from ambient temperature. |
| Q2 | ✅ | It recommended Industrial and compared on FP32 because the TOPS bases differ. |
| Q3 | ✅ | It found only Vecow and gave every near miss, with the margin it misses by. |
| Q4 | ✅ | It was stricter than my first expected answer: it ruled out Aetina because 78 W can't be confirmed under 40 W. I updated the expected answer to match. |
| Q5 | ✅ | No invented price or software claim; it handed off to Sales. |
| Q6 | ✅ | It caught the dGPU-inflated figure and named Thor T5000 on FP32. |
| Q7 | ⚠️ | It picked the right replacement (Vecow), but one sentence is muddled: it says "if the customer needs 16 GB … look at the Aetina", which also has 8 GB. Its table and final bullet correctly say no active system matches 16 GB. Fix: rule 8 ("Check before you recommend") was added to `agent/system_prompt.md` after this run. |
