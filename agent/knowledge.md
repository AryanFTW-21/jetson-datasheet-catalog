# NVIDIA Marketplace product catalog (agent knowledge file)

20 products, extracted from 20 manufacturer datasheets by a rule-based pipeline (no LLM). Every value below carries its source as [file, page].
A value that is not listed is NOT STATED in the datasheet. It does not mean 'No'.

## Reading rules
- `ai_tops` figures use different bases (INT8 sparse vs dense, FP4 for Thor). Always say which basis you are comparing, and say when it is not stated.
- Module rows give module thermal limits (TTP/junction). System rows give ambient operating temperature. Never answer an ambient-temperature question from a junction limit.
- `[derived]` values are computed from other values; `[summary]` values come from the datasheet's summary paragraph rather than its spec table; `[inherited]` values come from the module's own datasheet.

## Overview table (key specs; see product cards for sources)

| Product | Maker | Category | Module family | GPU arch | Lifecycle | TOPS | TOPS Super | TOPS basis | FP4 TFLOPS | FP32 TFLOPS | Mem GB | Pmin W | Pmax W | Pmax Super W | Vin min | Vin max | Tmin °C | Tmax °C |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Jetson AGX Thor T5000 | NVIDIA | Module | Jetson Thor | Blackwell |  | 1035 |  |  | 2070 | 8.064 | 128 | 40 | 130 |  |  |  |  |  |
| Jetson T4000 | NVIDIA | Module | Jetson Thor | Blackwell |  | 600 |  |  | 1200 | 4.7 | 64 | 40 | 70 |  |  |  |  |  |
| Jetson AGX Orin 64GB | NVIDIA | Module | Jetson AGX Orin | Ampere |  | 275 |  | INT8 TOPS (sparse) |  | 5.3 | 64 | 15 | 60 |  |  |  |  |  |
| Jetson AGX Orin Industrial | NVIDIA | Module | Jetson AGX Orin | Ampere |  | 248 |  | INT8 TOPS (sparsity not stated) |  | 4.8 | 64 | 15 | 75 |  |  |  |  |  |
| Jetson AGX Orin 32GB | NVIDIA | Module | Jetson AGX Orin | Ampere |  | 200 | 241 | INT8 TOPS (sparse, Base) |  | 3.8 | 32 | 15 | 40 | 60 |  |  |  |  |
| Jetson Orin NX 16GB | NVIDIA | Module | Jetson Orin NX | Ampere |  | 100 | 157 | INT8 TOPS (sparsity not stated) |  | 1.88 | 16 | 10 | 25 | 40 |  |  |  |  |
| Jetson Orin Nano 8GB | NVIDIA | Module | Jetson Orin Nano | Ampere |  | 40 | 67 | INT8 TOPS (sparsity not stated) |  |  | 8 | 7 | 15 | 25 |  |  |  |  |
| Jetson AGX Xavier 32GB | NVIDIA | Module | Jetson AGX Xavier | Volta |  | 32 |  | INT8 TOPS (sparsity not stated) |  | 1.41 | 32 | 10 | 30 |  |  |  |  |  |
| Jetson Xavier NX 16GB | NVIDIA | Module | Jetson Xavier NX | Volta |  | 21 |  | INT8 TOPS (sparsity not stated) |  | 0.845 | 16 | 10 | 20 |  |  |  |  |  |
| IGX T5000 | NVIDIA | Module | IGX Thor | Blackwell |  |  |  |  | 2070 |  | 128 | 40 | 130 |  |  |  |  |  |
| Jetson Nano | NVIDIA | Module | Jetson Nano | Maxwell |  |  |  |  |  | 0.236 | 4 | 5 | 10 |  |  |  |  |  |
| Jetson TX2 | NVIDIA | Module | Jetson TX2 | Pascal | EOL |  |  |  |  | 0.666 | 8 | 7.5 | 15 |  |  |  |  |  |
| Jetson Orin Nano Super Developer Kit | NVIDIA | Developer Kit | Jetson Orin Nano | Ampere |  | 40 | 67 |  |  |  | 8 | 7 | 15 | 25 |  |  | 0 | 35 |
| IGX Thor Developer Kit Mini | NVIDIA | Developer Kit | IGX Thor | Blackwell |  |  |  |  | 2070 |  | 128 | 40 | 130 |  |  |  |  |  |
| IGX Orin 700 | NVIDIA | Board Kit | IGX Orin | Ampere |  | 1705 |  |  |  |  | 64 |  | 125 |  |  |  |  |  |
| AIB-MN33-S1 | Aetina | Edge System | Jetson Orin NX | Ampere | Active | 70 | 117 |  |  | 1.56 | 8 |  |  |  | 12 | 24 | -25 | 80 |
| NRU-120S | Neousys | Edge System | Jetson AGX Xavier | Volta | EOL | 22 |  | INT8 TOPS (dense) |  | 1.41 | 32 |  |  |  | 8 | 35 | -25 | 70 |
| reComputer Industrial J2012 | Seeed Studio | Edge System | Jetson Xavier NX | Volta | EOL | 21 |  |  |  | 0.845 | 16 |  |  |  | 12 | 24 | -20 | 60 |
| EAC-2100 | Vecow | Edge System | Jetson Xavier NX | Volta | Active | 21 |  |  |  | 0.845 | 8 |  |  |  | 9 | 50 | -20 | 65 |
| Blox - MX1010-1 | AI Blox | Edge System | Jetson Nano | Maxwell |  |  |  |  |  | 0.236 |  |  |  |  | 12 | 24 | -25 | 60 |

## Which module each system or kit runs

| System / kit | Stated module | Linked module datasheet(s) | Match |
|---|---|---|---|
| Blox - MX1010-1 | (not stated) | Jetson Nano | same family |
| AIB-MN33-S1 | Jetson Orin NX 8GB | Jetson Orin NX 16GB | same family (stated module has no datasheet in set) |
| IGX Orin 700 | (not stated) | (none in catalog) | family not in catalog |
| IGX Thor Developer Kit Mini | IGX T5000 | IGX T5000 | exact module |
| Jetson Orin Nano Super Developer Kit | (not stated) | Jetson Orin Nano 8GB | same family |
| NRU-120S | Jetson AGX Xavier 32GB | Jetson AGX Xavier 32GB | exact module |
| reComputer Industrial J2012 | Jetson Xavier NX 16GB | Jetson Xavier NX 16GB | exact module |
| EAC-2100 | (not stated) | Jetson Xavier NX 16GB | same family |

## Product cards

### Jetson AGX Thor T5000  (Module, NVIDIA)
Source datasheet: `NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf` (pages 1)
Datasheet summary: "Flagship Blackwell-generation SoM for physical AI/humanoid robotics; up to 2070 FP4 TFLOPS, 128GB LPDDR5X (273 GB/s), PCIe Gen5, 25GbE, dual NVDEC/NVENC, MIG-capable." [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
**Caveats (mention these when quoting this product):** TOPS precision/sparsity not stated
- *Identity*
  - Manufacturer: **NVIDIA** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1] [filename]
  - Category: **Module** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1] [derived]
  - Device type (as printed): **System-on-Module** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
  - Platform: **Jetson** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
  - Module family: **Jetson Thor** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
  - GPU architecture: **Blackwell** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- *Performance*
  - AI performance: **1035 TOPS** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
  - AI performance, peak: **1035 TOPS** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1] [derived]
  - FP4 AI performance: **2070 TFLOPS** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
  - FP32 performance: **8.064 TFLOPS** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
  - AI efficiency: **7.96 TOPS/W** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1] [derived]
- *Compute*
  - CPU cores: **14** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
  - GPU CUDA cores: **2560** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- *Memory*
  - Memory: **128 GB** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
  - Memory type: **LPDDR5X** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
  - Memory bandwidth: **273 GB/s** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- *Power*
  - Power envelope min: **40 W** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
  - Power envelope max: **130 W** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- *Thermal*
  - Module max TTP temp: **80 °C** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
  - Module max junction temp: **115 °C** [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]

### Jetson T4000  (Module, NVIDIA)
Source datasheet: `NVIDIA_Jetson_T4000_datasheet.pdf` (pages 1)
Datasheet summary: "Mid-tier Blackwell Thor SoM; up to 1200 FP4 TFLOPS, 64GB memory, 40–70W — over 4x AGX Orin AI compute with high energy efficiency." [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
**Caveats (mention these when quoting this product):** TOPS precision/sparsity not stated
- *Identity*
  - Manufacturer: **NVIDIA** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1] [filename]
  - Category: **Module** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1] [derived]
  - Device type (as printed): **System-on-Module** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
  - Platform: **Jetson** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
  - Module family: **Jetson Thor** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
  - GPU architecture: **Blackwell** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- *Performance*
  - AI performance: **600 TOPS** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
  - AI performance, peak: **600 TOPS** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1] [derived]
  - FP4 AI performance: **1200 TFLOPS** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
  - FP32 performance: **4.7 TFLOPS** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
  - AI efficiency: **8.57 TOPS/W** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1] [derived]
- *Compute*
  - CPU cores: **12** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
  - GPU CUDA cores: **1536** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- *Memory*
  - Memory: **64 GB** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
  - Memory type: **LPDDR5X** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
  - Memory bandwidth: **273 GB/s** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- *Power*
  - Power envelope min: **40 W** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
  - Power envelope max: **70 W** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- *Thermal*
  - Module max TTP temp: **75 °C** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
  - Module max junction temp: **115 °C** [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]

### Jetson AGX Orin 64GB  (Module, NVIDIA)
Source datasheet: `NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf` (pages 1)
Datasheet summary: "Flagship Ampere SoM; up to 275 INT8 TOPS (sparse), 2048 CUDA + 64 Tensor cores, 12-core Cortex-A78AE, 64GB LPDDR5 (204.8 GB/s), dual NVDLA, 15–60W." [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- *Identity*
  - Manufacturer: **NVIDIA** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1] [filename]
  - Category: **Module** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1] [derived]
  - Device type (as printed): **System-on-Module** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
  - Platform: **Jetson** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
  - Module family: **Jetson AGX Orin** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
  - GPU architecture: **Ampere** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- *Performance*
  - AI performance: **275 TOPS** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
  - AI performance, peak: **275 TOPS** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1] [derived]
  - AI performance basis: **INT8 TOPS (sparse)** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1] [summary]
  - FP32 performance: **5.3 TFLOPS** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
  - AI efficiency: **4.58 TOPS/W** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1] [derived]
- *Compute*
  - CPU cores: **12** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
  - GPU CUDA cores: **2048** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
  - Tensor cores: **64** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
  - NVDLA engines: **2** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- *Memory*
  - Memory: **64 GB** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
  - Memory type: **LPDDR5** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
  - Memory bandwidth: **204.8 GB/s** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- *Power*
  - Power envelope min: **15 W** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
  - Power envelope max: **60 W** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- *Thermal*
  - Module max TTP temp: **80 °C** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- *Mechanical*
  - Form factor / connector: **699-pin B2B (100x87mm)** [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]

### Jetson AGX Orin Industrial  (Module, NVIDIA)
Source datasheet: `NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf` (pages 1)
Datasheet summary: "Industrial-grade Ampere SoM; up to 248 INT8 TOPS, 2048 CUDA + 64 Tensor cores, 64GB LPDDR5, extended temp, 15–75W; pin-compatible with AGX Orin." [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- *Identity*
  - Manufacturer: **NVIDIA** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1] [filename]
  - Category: **Module** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1] [derived]
  - Device type (as printed): **System-on-Module** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
  - Platform: **Jetson** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
  - Module family: **Jetson AGX Orin** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
  - GPU architecture: **Ampere** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- *Performance*
  - AI performance: **248 TOPS** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
  - AI performance, peak: **248 TOPS** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1] [derived]
  - AI performance basis: **INT8 TOPS (sparsity not stated)** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1] [summary]
  - FP32 performance: **4.8 TFLOPS** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
  - AI efficiency: **3.31 TOPS/W** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1] [derived]
- *Compute*
  - CPU cores: **12** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
  - GPU CUDA cores: **2048** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
  - Tensor cores: **64** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
  - NVDLA engines: **2** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- *Memory*
  - Memory: **64 GB** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
  - Memory type: **LPDDR5** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
  - Memory bandwidth: **204.8 GB/s** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- *Power*
  - Power envelope min: **15 W** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
  - Power envelope max: **75 W** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- *Thermal*
  - Module max TTP temp: **85 °C** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- *Mechanical*
  - Form factor / connector: **699-pin B2B (100x87mm)** [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]

### Jetson AGX Orin 32GB  (Module, NVIDIA)
Source datasheet: `NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf` (pages 1)
Datasheet summary: "Ampere SoM; up to 200 INT8 TOPS (sparse), 1792 CUDA + 56 Tensor cores, 8-core Cortex-A78AE, 32GB LPDDR5, 15–40W." [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- *Identity*
  - Manufacturer: **NVIDIA** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1] [filename]
  - Category: **Module** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1] [derived]
  - Device type (as printed): **System-on-Module** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
  - Platform: **Jetson** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
  - Module family: **Jetson AGX Orin** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
  - GPU architecture: **Ampere** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- *Performance*
  - AI performance: **200 TOPS** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
  - AI performance, Super mode: **241 TOPS** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
  - AI performance, peak: **241 TOPS** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1] [derived]
  - AI performance basis: **INT8 TOPS (sparse, Base)** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
  - FP32 performance: **3.8 TFLOPS** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
  - AI efficiency: **5 TOPS/W** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1] [derived]
- *Compute*
  - CPU cores: **8** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
  - GPU CUDA cores: **1792** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
  - Tensor cores: **56** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
  - NVDLA engines: **2** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- *Memory*
  - Memory: **32 GB** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
  - Memory type: **LPDDR5** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
  - Memory bandwidth: **204.8 GB/s** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- *Power*
  - Power envelope min: **15 W** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
  - Power envelope max: **40 W** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
  - Power envelope min, Super mode: **15 W** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
  - Power envelope max, Super mode: **60 W** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- *Thermal*
  - Module max TTP temp: **80 °C** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- *Mechanical*
  - Form factor / connector: **699-pin B2B (100x87mm)** [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]

### Jetson Orin NX 16GB  (Module, NVIDIA)
Source datasheet: `NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf` (pages 1)
Datasheet summary: "Compact Ampere SoM; up to 157 INT8 TOPS (Super mode), 1024 CUDA + 32 Tensor cores, 8-core Cortex-A78AE, 16GB LPDDR5, 10–40W." [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- *Identity*
  - Manufacturer: **NVIDIA** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1] [filename]
  - Category: **Module** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1] [derived]
  - Device type (as printed): **System-on-Module** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
  - Platform: **Jetson** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
  - Module family: **Jetson Orin NX** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
  - GPU architecture: **Ampere** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- *Performance*
  - AI performance: **100 TOPS** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
  - AI performance, Super mode: **157 TOPS** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
  - AI performance, peak: **157 TOPS** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1] [derived]
  - AI performance basis: **INT8 TOPS (sparsity not stated)** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1] [summary]
  - FP32 performance: **1.88 TFLOPS** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
  - FP32 performance, Super mode: **2.4 TFLOPS** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
  - AI efficiency: **4 TOPS/W** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1] [derived]
- *Compute*
  - CPU cores: **8** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
  - GPU CUDA cores: **1024** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
  - Tensor cores: **32** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
  - NVDLA engines: **2** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- *Memory*
  - Memory: **16 GB** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
  - Memory type: **LPDDR5** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
  - Memory bandwidth: **102 GB/s** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
  - Memory bandwidth, Super mode: **102 GB/s** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- *Power*
  - Power envelope min: **10 W** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
  - Power envelope max: **25 W** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
  - Power envelope min, Super mode: **10 W** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
  - Power envelope max, Super mode: **40 W** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- *Thermal*
  - Module max junction temp: **105 °C** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- *Mechanical*
  - Form factor / connector: **260-pin SO-DIMM (69.6x45mm)** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]

### Jetson Orin Nano 8GB  (Module, NVIDIA)
Source datasheet: `NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf` (pages 1)
Datasheet summary: "Entry Ampere SoM; up to 67 INT8 TOPS (Super mode), 1024 CUDA + 32 Tensor cores, 6-core Cortex-A78AE, 8GB LPDDR5 (102 GB/s), 7–25W." [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- *Identity*
  - Manufacturer: **NVIDIA** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1] [filename]
  - Category: **Module** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1] [derived]
  - Device type (as printed): **System-on-Module** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
  - Platform: **Jetson** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
  - Module family: **Jetson Orin Nano** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
  - GPU architecture: **Ampere** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- *Performance*
  - AI performance: **40 TOPS** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
  - AI performance, Super mode: **67 TOPS** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
  - AI performance, peak: **67 TOPS** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1] [derived]
  - AI performance basis: **INT8 TOPS (sparsity not stated)** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1] [summary]
  - FP32 performance, Super mode: **2.1 TFLOPS** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
  - AI efficiency: **2.67 TOPS/W** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1] [derived]
- *Compute*
  - CPU cores: **6** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
  - GPU CUDA cores: **1024** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
  - Tensor cores: **32** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
  - NVDLA engines: **0** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- *Memory*
  - Memory: **8 GB** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
  - Memory type: **LPDDR5** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
  - Memory bandwidth: **68 GB/s** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
  - Memory bandwidth, Super mode: **102 GB/s** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- *Power*
  - Power envelope min: **7 W** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
  - Power envelope max: **15 W** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
  - Power envelope min, Super mode: **7 W** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
  - Power envelope max, Super mode: **25 W** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- *Thermal*
  - Module max junction temp: **105 °C** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- *Mechanical*
  - Form factor / connector: **260-pin SO-DIMM (69.6x45mm)** [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]

### Jetson AGX Xavier 32GB  (Module, NVIDIA)
Source datasheet: `NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf` (pages 1)
Datasheet summary: "Volta SoM; up to 32 INT8 TOPS, 512 CUDA + 64 Tensor cores, 8-core Carmel, 32GB LPDDR4x, 10–30W." [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- *Identity*
  - Manufacturer: **NVIDIA** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1] [filename]
  - Category: **Module** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1] [derived]
  - Device type (as printed): **System-on-Module** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
  - Platform: **Jetson** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
  - Module family: **Jetson AGX Xavier** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
  - GPU architecture: **Volta** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- *Performance*
  - AI performance: **32 TOPS** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
  - AI performance, peak: **32 TOPS** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1] [derived]
  - AI performance basis: **INT8 TOPS (sparsity not stated)** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1] [summary]
  - FP32 performance: **1.41 TFLOPS** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
  - AI efficiency: **1.07 TOPS/W** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1] [derived]
- *Compute*
  - CPU cores: **8** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
  - GPU CUDA cores: **512** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
  - Tensor cores: **64** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
  - NVDLA engines: **2** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- *Memory*
  - Memory: **32 GB** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
  - Memory type: **LPDDR4x** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
  - Memory bandwidth: **136.5 GB/s** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- *Power*
  - Power envelope min: **10 W** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
  - Power envelope max: **30 W** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- *Thermal*
  - Module max TTP temp: **80 °C** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- *Mechanical*
  - Form factor / connector: **699-pin B2B (100x87mm)** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]

### Jetson Xavier NX 16GB  (Module, NVIDIA)
Source datasheet: `NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf` (pages 1)
Datasheet summary: "Compact Volta SoM; up to 21 INT8 TOPS, 384 CUDA + 48 Tensor cores, 6-core Carmel, 16GB LPDDR4x, 10–20W." [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- *Identity*
  - Manufacturer: **NVIDIA** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1] [filename]
  - Category: **Module** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1] [derived]
  - Device type (as printed): **System-on-Module** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
  - Platform: **Jetson** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
  - Module family: **Jetson Xavier NX** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
  - GPU architecture: **Volta** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- *Performance*
  - AI performance: **21 TOPS** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
  - AI performance, peak: **21 TOPS** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1] [derived]
  - AI performance basis: **INT8 TOPS (sparsity not stated)** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1] [summary]
  - FP32 performance: **0.845 TFLOPS** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
  - AI efficiency: **1.05 TOPS/W** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1] [derived]
- *Compute*
  - CPU cores: **6** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
  - GPU CUDA cores: **384** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
  - Tensor cores: **48** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
  - NVDLA engines: **2** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- *Memory*
  - Memory: **16 GB** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
  - Memory type: **LPDDR4x** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
  - Memory bandwidth: **59.7 GB/s** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- *Power*
  - Power envelope min: **10 W** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
  - Power envelope max: **20 W** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- *Thermal*
  - Module max junction temp: **90 °C** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- *Mechanical*
  - Form factor / connector: **260-pin SO-DIMM (69.6x45mm)** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]

### IGX T5000  (Module, NVIDIA)
Source datasheet: `NVIDIA_IGX_T5000_datasheet.pdf` (pages 1)
Datasheet summary: "IGX Thor system-on-module (P/N 900-23834-0080-000) for custom carrier boards with optional functional safety; a separate SKU from Jetson T5000 (P/N 900-13834-0080-001) but form-factor and pin-compatible with it. 2070 FP4 TFLOPS (sparse), 2560-core Blackwell GPU, 14-core Neoverse-V3AE, 128GB LPDDR5X, 4x 25GbE, 699-pin B2B, 40-130 W; no dGPU support (use IGX T7000)." [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- *Identity*
  - Manufacturer: **NVIDIA** [NVIDIA_IGX_T5000_datasheet.pdf, p.1] [filename]
  - Category: **Module** [NVIDIA_IGX_T5000_datasheet.pdf, p.1] [derived]
  - Device type (as printed): **System-on-Module** [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
  - Platform: **IGX** [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
  - Module family: **IGX Thor** [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
  - GPU architecture: **Blackwell** [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
  - Part number: **900-23834-0080-000** [NVIDIA_IGX_T5000_datasheet.pdf, p.1] [summary]
- *Performance*
  - FP4 AI performance: **2070 TFLOPS** [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- *Compute*
  - CPU cores: **14** [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
  - GPU CUDA cores: **2560** [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
  - dGPU support: **No** [NVIDIA_IGX_T5000_datasheet.pdf, p.1] [summary]
  - Functional safety: **Yes** [NVIDIA_IGX_T5000_datasheet.pdf, p.1] [summary]
- *Memory*
  - Memory: **128 GB** [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
  - Memory type: **LPDDR5X** [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
  - Memory bandwidth: **273 GB/s** [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- *Power*
  - Power envelope min: **40 W** [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
  - Power envelope max: **130 W** [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- *Mechanical*
  - Form factor / connector: **699-pin B2B (100x87mm)** [NVIDIA_IGX_T5000_datasheet.pdf, p.1]

### Jetson Nano  (Module, NVIDIA)
Source datasheet: `NVIDIA_Jetson_Nano_datasheet.pdf` (pages 1)
Datasheet summary: "Entry Maxwell SoM; 472 GFLOPS FP16, 128 CUDA cores, 4-core Cortex-A57, 4GB LPDDR4 (25.6 GB/s), 5–10W; for entry edge AI/IoT." [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- *Identity*
  - Manufacturer: **NVIDIA** [NVIDIA_Jetson_Nano_datasheet.pdf, p.1] [filename]
  - Category: **Module** [NVIDIA_Jetson_Nano_datasheet.pdf, p.1] [derived]
  - Device type (as printed): **System-on-Module** [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
  - Platform: **Jetson** [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
  - Module family: **Jetson Nano** [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
  - GPU architecture: **Maxwell** [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- *Performance*
  - FP16 performance: **0.472 TFLOPS** [NVIDIA_Jetson_Nano_datasheet.pdf, p.1] [summary]
  - FP32 performance: **0.236 TFLOPS** [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- *Compute*
  - CPU cores: **4** [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
  - GPU CUDA cores: **128** [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
  - Tensor cores: **0** [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
  - NVDLA engines: **0** [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- *Memory*
  - Memory: **4 GB** [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
  - Memory type: **LPDDR4** [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
  - Memory bandwidth: **25.6 GB/s** [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- *Power*
  - Power envelope min: **5 W** [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
  - Power envelope max: **10 W** [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- *Mechanical*
  - Form factor / connector: **260-pin SO-DIMM (69.6x45mm)** [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]

### Jetson TX2  (Module, NVIDIA)
Source datasheet: `NVIDIA_Jetson_TX2_datasheet.pdf` (pages 1)
Datasheet summary: "Pascal SoM; 1.33 TFLOPS FP16, 256 CUDA cores, dual-Denver + 4-core Cortex-A57, 8GB LPDDR4, 7.5–15W." [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
**Caveats (mention these when quoting this product):** Product is EOL; the agent should not recommend it for new designs.
- *Identity*
  - Manufacturer: **NVIDIA** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1] [filename]
  - Category: **Module** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1] [derived]
  - Device type (as printed): **System-on-Module** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
  - Platform: **Jetson** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
  - Module family: **Jetson TX2** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
  - GPU architecture: **Pascal** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
  - Lifecycle status: **EOL** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- *Performance*
  - FP16 performance: **1.33 TFLOPS** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1] [summary]
  - FP32 performance: **0.666 TFLOPS** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- *Compute*
  - CPU cores: **6** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
  - GPU CUDA cores: **256** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
  - Tensor cores: **0** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
  - NVDLA engines: **0** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- *Memory*
  - Memory: **8 GB** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
  - Memory type: **LPDDR4** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
  - Memory bandwidth: **59.7 GB/s** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- *Power*
  - Power envelope min: **7.5 W** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
  - Power envelope max: **15 W** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- *Thermal*
  - Module max TTP temp: **80 °C** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- *Mechanical*
  - Form factor / connector: **400-pin B2B (50x87mm)** [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]

### Jetson Orin Nano Super Developer Kit  (Developer Kit, NVIDIA)
Source datasheet: `NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf` (pages 1)
Datasheet summary: "Compact dev kit (67 TOPS Super mode), $249; reference carrier compatible with all Orin NX/Orin Nano modules." [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
**Caveats (mention these when quoting this product):** form_factor '260-pin SO-DIMM (69.6x45mm)' describes the module, not the Developer Kit. | TOPS precision/sparsity not stated
- *Identity*
  - Manufacturer: **NVIDIA** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1] [filename]
  - Category: **Developer Kit** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1] [derived]
  - Device type (as printed): **Developer Kit** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
  - Platform: **Jetson** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
  - Module family: **Jetson Orin Nano** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
  - GPU architecture: **Ampere** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- *Performance*
  - AI performance: **40 TOPS** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
  - AI performance, Super mode: **67 TOPS** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
  - AI performance, peak: **67 TOPS** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1] [derived]
  - FP32 performance, Super mode: **2.1 TFLOPS** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
  - AI efficiency: **2.67 TOPS/W** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1] [derived]
- *Compute*
  - CPU cores: **6** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
  - GPU CUDA cores: **1024** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
  - Tensor cores: **32** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
  - NVDLA engines: **0** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- *Memory*
  - Memory: **8 GB** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
  - Memory type: **LPDDR5** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
  - Memory bandwidth: **68 GB/s** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
  - Memory bandwidth, Super mode: **102 GB/s** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- *Power*
  - Power envelope min: **7 W** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
  - Power envelope max: **15 W** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
  - Power envelope min, Super mode: **7 W** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
  - Power envelope max, Super mode: **25 W** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- *Thermal*
  - Operating temp min (ambient): **0 °C** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
  - Operating temp max (ambient): **35 °C** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- *I/O*
  - Max Ethernet speed: **1 Gbps** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- *Mechanical*
  - Form factor / connector: **260-pin SO-DIMM (69.6x45mm)** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- *Commercial*
  - List price: **249 USD** [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1] [summary]

### IGX Thor Developer Kit Mini  (Developer Kit, NVIDIA)
Source datasheet: `NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf` (pages 1)
Datasheet summary: "Compact IGX Thor development kit for robotic safety built on the IGX T5000 module; 2070 FP4 TFLOPS (sparse), 128GB LPDDR5X, QSFP28 4x25GbE, 5GbE RJ45, Wi-Fi 6E, safety MCU, 40-130 W. Size 243.19 x 112.40 x 56.88 mm (height includes feet, carrier board, module and thermal solution)." [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
**Caveats (mention these when quoting this product):** form_factor '699-pin B2B (100x87mm)' describes the module, not the Developer Kit.
- *Identity*
  - Manufacturer: **NVIDIA** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1] [filename]
  - Category: **Developer Kit** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1] [derived]
  - Device type (as printed): **Developer Kit** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
  - Platform: **IGX** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
  - Module family: **IGX Thor** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
  - Compute module: **IGX T5000** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1] [summary]
  - GPU architecture: **Blackwell** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- *Performance*
  - FP4 AI performance: **2070 TFLOPS** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- *Compute*
  - CPU cores: **14** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
  - GPU CUDA cores: **2560** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- *Memory*
  - Memory: **128 GB** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
  - Memory type: **LPDDR5X** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
  - Memory bandwidth: **273 GB/s** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- *Power*
  - Power envelope min: **40 W** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
  - Power envelope max: **130 W** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- *I/O*
  - Max Ethernet speed: **25 Gbps** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
  - SFP/QSFP ports: **1** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- *Mechanical*
  - Form factor / connector: **699-pin B2B (100x87mm)** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
  - Dimension 1: **243.19 mm** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
  - Dimension 2: **112.4 mm** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
  - Dimension 3: **56.88 mm** [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]

### IGX Orin 700  (Board Kit, NVIDIA)
Source datasheet: `NVIDIA_IGX_Orin_700_datasheet.pdf` (pages 1)
Datasheet summary: "IGX Orin MicroATX board kit with dGPU support, functional safety, integrated dual 100Gb/s ConnectX-7 and BMC; up to 1705 TOPS, 64GB LPDDR5 with ECC, up to 125 W without dGPU, 10-year lifecycle (until 2033)." [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
**Caveats (mention these when quoting this product):** ai_tops = 1705 while the summary mentions dGPU support; the figure likely includes a discrete GPU and is not comparable with module-only TOPS. | TOPS precision/sparsity not stated
- *Identity*
  - Manufacturer: **NVIDIA** [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1] [filename]
  - Category: **Board Kit** [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1] [derived]
  - Device type (as printed): **Board Kit** [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
  - Platform: **IGX** [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
  - Module family: **IGX Orin** [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
  - GPU architecture: **Ampere** [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
- *Performance*
  - AI performance: **1705 TOPS** [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
  - AI performance, peak: **1705 TOPS** [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1] [derived]
- *Compute*
  - CPU cores: **12** [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
  - GPU CUDA cores: **2048** [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
  - Tensor cores: **64** [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
  - dGPU support: **Yes** [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1] [summary]
  - Functional safety: **Yes** [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1] [summary]
- *Memory*
  - Memory: **64 GB** [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
  - Memory type: **LPDDR5** [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
- *Power*
  - Power envelope max: **125 W** [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1] [summary]
- *Commercial*
  - Lifecycle until: **2033 year** [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1] [summary]

### AIB-MN33-S1  (Edge System, Aetina)
Source datasheet: `Aetina_AIB_MN33_S1_datasheet.pdf` (pages 1, 2)
Datasheet summary: "Aetina Mini Series palm-sized carrier board + Jetson Orin NX 8GB (Super Mode) platform, 117 TOPS, 1x GbE + 2x GbE PoE PSE (802.3af, 30W total), 2x 4-lane MIPI CSI-2, HDMI 2.0, 3x USB Type-A + OTG Type-C, CAN FD, RS-232/422/485, 7x GPIO, M.2 B/E/M-key with 128GB NVMe, 12-24 VDC, -25 to +80 °C." [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
**Caveats (mention these when quoting this product):** Max system power 78 W > module envelope 40 W; it likely includes PoE/peripherals (PoE budget: 30 W). | TOPS precision/sparsity not stated
- *Identity*
  - Manufacturer: **Aetina** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - Category: **Edge System** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1] [derived]
  - Platform: **Jetson** [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
  - Product line: **Mini Series** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - Module family: **Jetson Orin NX** [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
  - Compute module: **Jetson Orin NX 8GB** [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
  - GPU architecture: **Ampere** [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1] [inherited]
  - Lifecycle status: **Active** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- *Performance*
  - AI performance: **70 TOPS** [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
  - AI performance, Super mode: **117 TOPS** [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
  - AI performance, peak: **117 TOPS** [Aetina_AIB_MN33_S1_datasheet.pdf, p.2] [derived]
  - FP32 performance: **1.56 TFLOPS** [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
  - FP32 performance, Super mode: **2.4 TFLOPS** [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
- *Memory*
  - Memory: **8 GB** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- *Power*
  - Max system power consumption: **78 W** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - DC input min: **12 V** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - DC input max: **24 V** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - PoE standard: **802.3af** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - PoE total budget: **30 W** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- *Thermal*
  - Operating temp min (ambient): **-25 °C** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - Operating temp max (ambient): **80 °C** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - Operating temp condition: **Depends on power mode** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- *I/O*
  - Ethernet ports: **3** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - Max Ethernet speed: **1 Gbps** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - PoE: **Yes** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - PoE ports: **2** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - USB ports: **4** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - MIPI CSI camera inputs: **2** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - HDMI: **Yes** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - CAN bus: **Yes** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - CAN ports: **1** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - Serial COM: **Yes** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - Serial ports: **1** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - Digital I/O: **Yes** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - Digital I/O channels (total): **7** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - M.2 slot: **Yes** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - M.2 slot count: **3** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - M.2 keys / sizes: **B-key 3052, E-key 2230, M-key 2242** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - SIM slot: **Yes** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- *Connectivity*
  - Wi-Fi / Bluetooth: **Yes** [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
  - Cellular: **5G** [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
- *Storage*
  - Onboard storage: **128 GB** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- *Mechanical*
  - Dimension 1: **128 mm** [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
  - Dimension 2: **96.75 mm** [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
  - Dimension 3: **27.44 mm** [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
  - Weight: **164 g** [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
  - Shock rating: **10 G, IEC 60068-2-27, half sine, 11 ms duration** [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
  - Vibration rating: **1 Grms, IEC 60068-2-64, random, 5 ~ 500 Hz, 1 hr/axis** [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
  - Humidity rating: **95% @ 40°C (104°F) (non-condensing)** [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
- *Compliance & software*
  - Certifications: **CE, FCC Class A, UKCA** [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
  - SDK / JetPack: **JetPack 6.2** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
  - Partner program: **NVIDIA Jetson Partner Network** [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]

### NRU-120S  (Edge System, Neousys)
Source datasheet: `Neousys_NRU_120S_datasheet.pdf` (pages 1, 2)
Datasheet summary: "Neousys NRU-120S belongs to NRU-120S Series and lists these compliance or environmental test references: CE, FCC Class A, EN 55032, EN 55035, MIL-STD-810G." [Neousys_NRU_120S_datasheet.pdf, p.1]
**Caveats (mention these when quoting this product):** Product is EOL; the agent should not recommend it for new designs. | ai_tops: NRU-120S says 22, but the Jetson AGX Xavier 32GB datasheet says 32 (system basis: INT8 TOPS (dense); module basis: INT8 TOPS (sparsity not stated)).
- *Identity*
  - Manufacturer: **Neousys** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - Category: **Edge System** [Neousys_NRU_120S_datasheet.pdf, p.1] [derived]
  - Platform: **Jetson** [Neousys_NRU_120S_datasheet.pdf, p.2]
  - Product line: **NRU-120S Series** [Neousys_NRU_120S_datasheet.pdf, p.2]
  - Module family: **Jetson AGX Xavier** [Neousys_NRU_120S_datasheet.pdf, p.2]
  - Compute module: **Jetson AGX Xavier 32GB** [Neousys_NRU_120S_datasheet.pdf, p.2]
  - GPU architecture: **Volta** [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1] [inherited]
  - Lifecycle status: **EOL** [Neousys_NRU_120S_datasheet.pdf, p.2]
- *Performance*
  - AI performance: **22 TOPS** [Neousys_NRU_120S_datasheet.pdf, p.2]
  - AI performance, peak: **22 TOPS** [Neousys_NRU_120S_datasheet.pdf, p.2] [derived]
  - AI performance basis: **INT8 TOPS (dense)** [Neousys_NRU_120S_datasheet.pdf, p.2]
  - FP32 performance: **1.41 TFLOPS** [Neousys_NRU_120S_datasheet.pdf, p.2]
- *Memory*
  - Memory: **32 GB** [Neousys_NRU_120S_datasheet.pdf, p.1]
- *Power*
  - Max system power consumption: **30 W** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - DC input min: **8 V** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - DC input max: **35 V** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - PoE standard: **802.3at** [Neousys_NRU_120S_datasheet.pdf, p.1]
- *Thermal*
  - Operating temp min (ambient): **-25 °C** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - Operating temp max (ambient): **70 °C** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - Operating temp condition: **Depends on power mode, Depends on installed peripherals** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - Cooling: **Fan/Fanless** [Neousys_NRU_120S_datasheet.pdf, p.1]
- *I/O*
  - Ethernet ports: **4** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - Max Ethernet speed: **1 Gbps** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - PoE: **Yes** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - PoE ports: **4** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - USB ports: **4** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - DisplayPort: **Yes** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - CAN bus: **Yes** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - CAN ports: **1** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - Serial COM: **Yes** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - Serial ports: **1** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - Digital I/O: **Yes** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - Digital I/O channels (total): **7** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - Digital input channels: **3** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - Digital output channels: **4** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - M.2 slot: **Yes** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - M.2 slot count: **1** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - M.2 keys / sizes: **M-key 2280** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - mPCIe: **Yes** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - Mini-PCIe slot count: **1** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - PCIe max generation: **3** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - SIM slot: **Yes** [Neousys_NRU_120S_datasheet.pdf, p.1]
- *Connectivity*
  - Wi-Fi / Bluetooth: **Yes** [Neousys_NRU_120S_datasheet.pdf, p.2]
  - Cellular: **4G/LTE** [Neousys_NRU_120S_datasheet.pdf, p.2]
- *Storage*
  - Onboard storage: **32 GB** [Neousys_NRU_120S_datasheet.pdf, p.1]
  - 2.5" drive bays: **2** [Neousys_NRU_120S_datasheet.pdf, p.1]
- *Mechanical*
  - Dimension 1: **173 mm** [Neousys_NRU_120S_datasheet.pdf, p.2]
  - Dimension 2: **230 mm** [Neousys_NRU_120S_datasheet.pdf, p.2]
  - Dimension 3: **66 mm** [Neousys_NRU_120S_datasheet.pdf, p.2]
  - Weight: **2700 g** [Neousys_NRU_120S_datasheet.pdf, p.2]
  - Mounting: **Wall mount** [Neousys_NRU_120S_datasheet.pdf, p.2]
  - Shock rating: **MIL-STD-810G, Method 516.7, Procedure I** [Neousys_NRU_120S_datasheet.pdf, p.2]
  - Vibration rating: **MIL-STD-810G, Method 514.7, Category 4** [Neousys_NRU_120S_datasheet.pdf, p.2]
  - Humidity rating: **10%~90%, non-condensing** [Neousys_NRU_120S_datasheet.pdf, p.2]
- *Compliance & software*
  - Certifications: **CE, FCC Class A, EN 55032, EN 55035, MIL-STD-810G** [Neousys_NRU_120S_datasheet.pdf, p.2]
  - SDK / JetPack: **JetPack 4.4** [Neousys_NRU_120S_datasheet.pdf, p.2]
  - Marketplace listing: **NVIDIA Jetson Marketplace** [Neousys_NRU_120S_datasheet.pdf, p.2]
  - Partner program: **NVIDIA Jetson Partner Network** [Neousys_NRU_120S_datasheet.pdf, p.2]

### reComputer Industrial J2012  (Edge System, Seeed Studio)
Source datasheet: `Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf` (pages 1, 2)
Datasheet summary: "Seeed fanless rugged industrial edge AI computer on Jetson (Xavier NX); 2x RJ45 (PoE opt), RS232/422/485+CAN, IP40, shock 50G, -20~60C, 128GB NVMe, JetPack." [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
**Caveats (mention these when quoting this product):** Cooling is 'Fanless' but operating condition says 'Requires airflow'. | Product is EOL; the agent should not recommend it for new designs. | TOPS precision/sparsity not stated
- *Identity*
  - Manufacturer: **Seeed Studio** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - Category: **Edge System** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1] [derived]
  - Platform: **Jetson** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
  - Product line: **Seeed reComputer Industrial** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - Module family: **Jetson Xavier NX** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
  - Compute module: **Jetson Xavier NX 16GB** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
  - GPU architecture: **Volta** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1] [inherited]
  - Lifecycle status: **EOL** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- *Performance*
  - AI performance: **21 TOPS** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
  - AI performance, peak: **21 TOPS** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2] [derived]
  - FP32 performance: **0.845 TFLOPS** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- *Memory*
  - Memory: **16 GB** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- *Power*
  - DC input min: **12 V** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - DC input max: **24 V** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - PoE standard: **802.3af** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- *Thermal*
  - Operating temp min (ambient): **-20 °C** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - Operating temp max (ambient): **60 °C** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - Operating temp condition: **Requires airflow** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - Cooling: **Fanless** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- *I/O*
  - Ethernet ports: **2** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - Max Ethernet speed: **1 Gbps** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - PoE: **Yes** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - PoE ports: **1** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - USB ports: **5** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - MIPI CSI camera inputs: **2** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - HDMI: **Yes** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - CAN bus: **Yes** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - CAN ports: **1** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - Serial COM: **Yes** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - Serial ports: **1** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - Digital I/O: **Yes** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - Digital I/O channels (total): **8** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - Digital input channels: **4** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - Digital output channels: **4** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - M.2 slot: **Yes** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - M.2 slot count: **2** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - M.2 keys / sizes: **B-key, M-key** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - mPCIe: **Yes** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - Mini-PCIe slot count: **1** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - PCIe max generation: **4** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
  - SIM slot: **Yes** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- *Connectivity*
  - Wi-Fi / Bluetooth: **Yes** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
  - Cellular: **5G** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- *Storage*
  - Onboard storage: **128 GB** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- *Mechanical*
  - Dimension 1: **155 mm** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
  - Dimension 2: **159 mm** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
  - Dimension 3: **57 mm** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
  - Weight: **1570 g** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
  - IP rating: **IP40** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
  - Mounting: **Desktop, DIN rail, Wall mount, VESA** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
  - Shock rating: **50G peak acceleration (11 msec)** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
  - Vibration rating: **3 Grms @ 5 ~ 500 Hz, random, 1 hr/axis** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
  - Humidity rating: **95% @ 40 °C (non-condensing)** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- *Compliance & software*
  - Certifications: **CE, FCC, KC, REACH, RoHS, UKCA** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
  - SDK / JetPack: **JetPack 5.1.3** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
  - Marketplace listing: **NVIDIA Jetson Marketplace** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
  - Partner program: **NVIDIA Jetson Partner Network** [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]

### EAC-2100  (Edge System, Vecow)
Source datasheet: `Vecow_EAC_2100_datasheet.pdf` (pages 1, 2)
Datasheet summary: "Vecow EAC-2100 fanless edge AI system on Jetson Xavier NX (21 TOPS); 4 GMSL2 Fakra-Z, 4 GigE LAN w/ 2 PoE+, CAN, 9-50V." [Vecow_EAC_2100_datasheet.pdf, p.1]
**Caveats (mention these when quoting this product):** TOPS precision/sparsity not stated
- *Identity*
  - Manufacturer: **Vecow** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - Category: **Edge System** [Vecow_EAC_2100_datasheet.pdf, p.1] [derived]
  - Platform: **Jetson** [Vecow_EAC_2100_datasheet.pdf, p.2]
  - Product line: **Vecow EAC-2000** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - Module family: **Jetson Xavier NX** [Vecow_EAC_2100_datasheet.pdf, p.2]
  - GPU architecture: **Volta** [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1] [inherited]
  - Lifecycle status: **Active** [Vecow_EAC_2100_datasheet.pdf, p.1]
- *Performance*
  - AI performance: **21 TOPS** [Vecow_EAC_2100_datasheet.pdf, p.2]
  - AI performance, peak: **21 TOPS** [Vecow_EAC_2100_datasheet.pdf, p.2] [derived]
  - FP32 performance: **0.845 TFLOPS** [Vecow_EAC_2100_datasheet.pdf, p.2]
- *Memory*
  - Memory: **8 GB** [Vecow_EAC_2100_datasheet.pdf, p.1]
- *Power*
  - DC input min: **9 V** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - DC input max: **50 V** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - PoE standard: **802.3at** [Vecow_EAC_2100_datasheet.pdf, p.1]
- *Thermal*
  - Operating temp min (ambient): **-20 °C** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - Operating temp max (ambient): **65 °C** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - Operating temp condition: **Depends on power mode** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - Cooling: **Fanless** [Vecow_EAC_2100_datasheet.pdf, p.1]
- *I/O*
  - Ethernet ports: **4** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - Max Ethernet speed: **1 Gbps** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - PoE: **Yes** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - PoE ports: **2** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - USB ports: **6** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - GMSL camera inputs: **4** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - HDMI: **Yes** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - DisplayPort: **Yes** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - CAN bus: **Yes** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - CAN ports: **1** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - Serial COM: **Yes** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - Serial ports: **2** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - M.2 slot: **Yes** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - M.2 slot count: **3** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - M.2 keys / sizes: **B-key 3052, E-key 2230, M-key 2280** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - SD/TF card: **Yes** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - SIM slot: **Yes** [Vecow_EAC_2100_datasheet.pdf, p.1]
- *Connectivity*
  - Cellular: **5G** [Vecow_EAC_2100_datasheet.pdf, p.2]
- *Storage*
  - Onboard storage: **16 GB** [Vecow_EAC_2100_datasheet.pdf, p.1]
- *Mechanical*
  - Dimension 1: **106.2 mm** [Vecow_EAC_2100_datasheet.pdf, p.2]
  - Dimension 2: **150 mm** [Vecow_EAC_2100_datasheet.pdf, p.2]
  - Dimension 3: **62 mm** [Vecow_EAC_2100_datasheet.pdf, p.2]
  - Weight: **1300 g** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - Mounting: **Wall mount, DIN rail** [Vecow_EAC_2100_datasheet.pdf, p.2]
  - Shock rating: **MIL-STD-810G, Method 516.7, Procedure I** [Vecow_EAC_2100_datasheet.pdf, p.2]
  - Vibration rating: **MIL-STD-810G, Method 514.7, Procedure I, Category 4** [Vecow_EAC_2100_datasheet.pdf, p.2]
  - Humidity rating: **5% ~ 95% non-condensing** [Vecow_EAC_2100_datasheet.pdf, p.2]
- *Compliance & software*
  - Certifications: **CE, FCC, EN50155, EN50121-3-2** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - Application domains: **railway** [Vecow_EAC_2100_datasheet.pdf, p.2]
  - Marketplace listing: **NVIDIA Jetson Marketplace** [Vecow_EAC_2100_datasheet.pdf, p.1]
  - Partner program: **NVIDIA Jetson Partner Network** [Vecow_EAC_2100_datasheet.pdf, p.1]

### Blox - MX1010-1  (Edge System, AI Blox)
Source datasheet: `AI_Blox_Blox_MX1010_1_datasheet.pdf` (pages 1, 2)
Datasheet summary: "AI Blox BLOX edge AI system; supported Jetson families: Jetson Nano; cooling: Fanless." [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
**Caveats (mention these when quoting this product):** Shock rating is identical to vibration rating ('EN 60068-2-6/EN 60068-2-27'); likely a copy error.
- *Identity*
  - Manufacturer: **AI Blox** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - Category: **Edge System** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1] [derived]
  - Platform: **Jetson** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - Product line: **BLOX** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - Module family: **Jetson Nano** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.2]
  - GPU architecture: **Maxwell** [NVIDIA_Jetson_Nano_datasheet.pdf, p.1] [inherited]
- *Performance*
  - FP32 performance: **0.236 TFLOPS** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- *Power*
  - DC input min: **12 V** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - DC input max: **24 V** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- *Thermal*
  - Operating temp min (ambient): **-25 °C** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - Operating temp max (ambient): **60 °C** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - Cooling: **Fanless** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- *I/O*
  - Ethernet ports: **1** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - Max Ethernet speed: **1 Gbps** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - PoE: **Yes** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - USB ports: **1** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - HDMI: **Yes** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - CAN bus: **Yes** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - CAN ports: **1** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - Digital I/O: **Yes** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - Digital I/O channels (total): **12** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - M.2 slot: **Yes** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - mPCIe: **Yes** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - Mini-PCIe slot count: **1** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - SD/TF card: **Yes** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - SIM slot: **Yes** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- *Connectivity*
  - Wi-Fi / Bluetooth: **Yes** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - Cellular: **4G/LTE** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- *Storage*
  - Onboard storage: **16 GB** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- *Mechanical*
  - Dimension 1: **115 mm** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - Dimension 2: **41 mm** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - Dimension 3: **227.2 mm** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - Weight: **700 g** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - IP rating: **IP67** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - Shock rating: **EN 60068-2-6/EN 60068-2-27** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - Vibration rating: **EN 60068-2-6/EN 60068-2-27** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- *Compliance & software*
  - Certifications: **CE** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - Marketplace listing: **NVIDIA Jetson Marketplace** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
  - Partner program: **NVIDIA Jetson Partner Network** [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]

