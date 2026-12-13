"""Catalog design: the columns, and how datasheet attributes map onto them.

``COLUMNS`` is the catalog schema, in display order. ``RULES`` maps the
attribute labels found in datasheets (plus common synonyms from other
vendors) to a parser and one or more catalog columns.

To support a new vendor's wording, add an alias here. No code changes needed.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

MODULE = "Module"
DEVKIT = "Developer Kit"
BOARDKIT = "Board Kit"
SYSTEM = "Edge System"
CATEGORIES = (MODULE, DEVKIT, BOARDKIT, SYSTEM)

ALL = CATEGORIES
NOT_MODULE = (DEVKIT, BOARDKIT, SYSTEM)
MODULES_AND_KITS = (MODULE, DEVKIT, BOARDKIT)


@dataclass(frozen=True)
class Column:
    key: str
    label: str
    group: str
    dtype: str  # text | int | float | bool
    unit: str = ""
    applies_to: tuple[str, ...] = ALL
    description: str = ""
    key_spec: bool = False  # a gap here is worth flagging in QA


C = Column
COLUMNS: list[Column] = [
    # --- Identity --------------------------------------------------------
    C("product_id", "Product ID", "Identity", "text", description="Stable ID derived from the datasheet file name."),
    C("product_name", "Product name", "Identity", "text", description="Datasheet title.", key_spec=True),
    C("manufacturer", "Manufacturer", "Identity", "text", description="From the Manufacturer row; NVIDIA sheets have none, so it falls back to the file-name prefix.", key_spec=True),
    C("product_category", "Category", "Identity", "text", description="Module, Developer Kit, Board Kit or Edge System. Normalized from Device Type, else inferred from the summary.", key_spec=True),
    C("device_type", "Device type (as printed)", "Identity", "text", description="Device Type exactly as printed."),
    C("platform", "Platform", "Identity", "text", description="Jetson or IGX.", key_spec=True),
    C("product_line", "Product line", "Identity", "text", applies_to=NOT_MODULE),
    C("module_family", "Module family", "Identity", "text", description="Jetson/IGX module family the product is (modules) or runs (systems). Main join key.", key_spec=True),
    C("compute_module", "Compute module", "Identity", "text", applies_to=NOT_MODULE, description="Exact module a system/kit ships with, from the table or summary."),
    C("gpu_architecture", "GPU architecture", "Identity", "text", key_spec=True, description="Maxwell, Pascal, Volta, Ampere, Blackwell. Systems inherit it from their module family's datasheet (cited)."),
    C("lifecycle_status", "Lifecycle status", "Identity", "text", description="Active / EOL as printed. Blank = not stated."),
    C("part_number", "Part number", "Identity", "text", description="From summary text (P/N ...)."),
    # --- Performance -----------------------------------------------------
    C("ai_tops", "AI performance", "Performance", "float", "TOPS", description="Max AI performance, base mode, as printed. Check ai_perf_basis before comparing across generations.", key_spec=True),
    C("ai_tops_super", "AI performance, Super mode", "Performance", "float", "TOPS", description="Max AI performance with JetPack 6.2 Super mode."),
    C("ai_tops_peak", "AI performance, peak", "Performance", "float", "TOPS", description="DERIVED: max(ai_tops, ai_tops_super). Use for 'at least N TOPS' filters."),
    C("ai_perf_basis", "AI performance basis", "Performance", "text", description="Precision and sparsity behind the TOPS figure (e.g. INT8 sparse). From the table, else the summary."),
    C("fp4_tflops", "FP4 AI performance", "Performance", "float", "TFLOPS", description="Blackwell (Thor) FP4 rating, sparse. Not comparable with INT8 TOPS."),
    C("fp16_tflops", "FP16 performance", "Performance", "float", "TFLOPS", description="From summary only (Nano, TX2)."),
    C("fp32_tflops", "FP32 performance", "Performance", "float", "TFLOPS", description="Max FP32 TFLOPS, base mode. Most comparable compute metric across all generations."),
    C("fp32_tflops_super", "FP32 performance, Super mode", "Performance", "float", "TFLOPS"),
    C("tops_per_watt", "AI efficiency", "Performance", "float", "TOPS/W", applies_to=MODULES_AND_KITS, description="DERIVED: ai_tops / power_max_w (base mode)."),
    # --- Compute ---------------------------------------------------------
    C("cpu_cores", "CPU cores", "Compute", "int", description="Systems only state this when they state the exact module."),
    C("cuda_cores", "GPU CUDA cores", "Compute", "int"),
    C("tensor_cores", "Tensor cores", "Compute", "int"),
    C("nvdla_engines", "NVDLA engines", "Compute", "int"),
    C("dgpu_support", "dGPU support", "Compute", "bool", description="From summary text (IGX)."),
    C("functional_safety", "Functional safety", "Compute", "bool", description="From summary text (IGX)."),
    # --- Memory ----------------------------------------------------------
    C("memory_gb", "Memory", "Memory", "float", "GB", key_spec=True),
    C("memory_type", "Memory type", "Memory", "text"),
    C("memory_bw_gbps", "Memory bandwidth", "Memory", "float", "GB/s"),
    C("memory_bw_super_gbps", "Memory bandwidth, Super mode", "Memory", "float", "GB/s"),
    # --- Power -----------------------------------------------------------
    C("power_min_w", "Power envelope min", "Power", "float", "W", applies_to=MODULES_AND_KITS, description="Lowest configurable power mode."),
    C("power_max_w", "Power envelope max", "Power", "float", "W", applies_to=MODULES_AND_KITS, key_spec=True, description="Highest power mode (base). For IGX Orin 700 this comes from the summary, without dGPU."),
    C("power_super_min_w", "Power envelope min, Super mode", "Power", "float", "W", applies_to=MODULES_AND_KITS),
    C("power_super_max_w", "Power envelope max, Super mode", "Power", "float", "W", applies_to=MODULES_AND_KITS),
    C("max_power_consumption_w", "Max system power consumption", "Power", "float", "W", applies_to=NOT_MODULE),
    C("input_voltage_min_v", "DC input min", "Power", "float", "V", applies_to=(SYSTEM,), key_spec=True),
    C("input_voltage_max_v", "DC input max", "Power", "float", "V", applies_to=(SYSTEM,), key_spec=True),
    C("poe_standard", "PoE standard", "Power", "text", applies_to=(SYSTEM,)),
    C("poe_budget_w", "PoE total budget", "Power", "float", "W", applies_to=(SYSTEM,)),
    # --- Thermal ---------------------------------------------------------
    C("op_temp_min_c", "Operating temp min (ambient)", "Thermal", "float", "°C", applies_to=NOT_MODULE, key_spec=True, description="Device ambient temperature. Not the same as module TTP/junction limits."),
    C("op_temp_max_c", "Operating temp max (ambient)", "Thermal", "float", "°C", applies_to=NOT_MODULE, key_spec=True),
    C("op_temp_condition", "Operating temp condition", "Thermal", "text", applies_to=NOT_MODULE),
    C("module_ttp_max_c", "Module max TTP temp", "Thermal", "float", "°C", applies_to=(MODULE,), description="Thermal Transfer Plate limit, a design limit rather than ambient."),
    C("module_tj_max_c", "Module max junction temp", "Thermal", "float", "°C", applies_to=(MODULE,)),
    C("cooling", "Cooling", "Thermal", "text", applies_to=(SYSTEM,)),
    # --- I/O -------------------------------------------------------------
    C("ethernet_ports", "Ethernet ports", "I/O", "int", applies_to=(SYSTEM,), key_spec=True),
    C("ethernet_max_gbps", "Max Ethernet speed", "I/O", "float", "Gbps", applies_to=NOT_MODULE),
    C("sfp_ports", "SFP/QSFP ports", "I/O", "int", applies_to=NOT_MODULE),
    C("poe", "PoE", "I/O", "bool", applies_to=(SYSTEM,)),
    C("poe_ports", "PoE ports", "I/O", "int", applies_to=(SYSTEM,)),
    C("usb_ports", "USB ports", "I/O", "int", applies_to=(SYSTEM,), key_spec=True),
    C("mipi_csi_inputs", "MIPI CSI camera inputs", "I/O", "int", applies_to=(SYSTEM,)),
    C("gmsl_inputs", "GMSL camera inputs", "I/O", "int", applies_to=(SYSTEM,)),
    C("hdmi", "HDMI", "I/O", "bool", applies_to=(SYSTEM,)),
    C("displayport", "DisplayPort", "I/O", "bool", applies_to=(SYSTEM,)),
    C("can_bus", "CAN bus", "I/O", "bool", applies_to=(SYSTEM,)),
    C("can_ports", "CAN ports", "I/O", "int", applies_to=(SYSTEM,)),
    C("serial_com", "Serial COM", "I/O", "bool", applies_to=(SYSTEM,)),
    C("serial_ports", "Serial ports", "I/O", "int", applies_to=(SYSTEM,)),
    C("digital_io", "Digital I/O", "I/O", "bool", applies_to=(SYSTEM,)),
    C("dio_channels", "Digital I/O channels (total)", "I/O", "int", applies_to=(SYSTEM,)),
    C("di_channels", "Digital input channels", "I/O", "int", applies_to=(SYSTEM,)),
    C("do_channels", "Digital output channels", "I/O", "int", applies_to=(SYSTEM,)),
    C("m2_slot", "M.2 slot", "I/O", "bool", applies_to=(SYSTEM,)),
    C("m2_slots", "M.2 slot count", "I/O", "int", applies_to=(SYSTEM,)),
    C("m2_keys", "M.2 keys / sizes", "I/O", "text", applies_to=(SYSTEM,)),
    C("mpcie", "mPCIe", "I/O", "bool", applies_to=(SYSTEM,)),
    C("mpcie_slots", "Mini-PCIe slot count", "I/O", "int", applies_to=(SYSTEM,)),
    C("pcie_max_gen", "PCIe max generation", "I/O", "int", applies_to=(SYSTEM,)),
    C("sd_card", "SD/TF card", "I/O", "bool", applies_to=(SYSTEM,)),
    C("sim_slot", "SIM slot", "I/O", "bool", applies_to=(SYSTEM,)),
    # --- Connectivity ----------------------------------------------------
    C("wifi_bt", "Wi-Fi / Bluetooth", "Connectivity", "bool", applies_to=(SYSTEM,)),
    C("cellular", "Cellular", "Connectivity", "text", applies_to=(SYSTEM,)),
    # --- Storage ---------------------------------------------------------
    C("storage_gb", "Onboard storage", "Storage", "float", "GB", applies_to=(SYSTEM,)),
    C("drive_bays_2_5in", "2.5\" drive bays", "Storage", "int", applies_to=(SYSTEM,)),
    # --- Mechanical / environmental --------------------------------------
    C("form_factor", "Form factor / connector", "Mechanical", "text", applies_to=(MODULE,), key_spec=True, description="Module connector and size. Kits copy their module's value."),
    C("length_mm", "Dimension 1", "Mechanical", "float", "mm", applies_to=NOT_MODULE, description="First dimension as printed (datasheets do not say W/D/H order)."),
    C("width_mm", "Dimension 2", "Mechanical", "float", "mm", applies_to=NOT_MODULE),
    C("height_mm", "Dimension 3", "Mechanical", "float", "mm", applies_to=NOT_MODULE),
    C("weight_g", "Weight", "Mechanical", "float", "g", applies_to=(SYSTEM,)),
    C("ip_rating", "IP rating", "Mechanical", "text", applies_to=(SYSTEM,)),
    C("mounting", "Mounting", "Mechanical", "text", applies_to=(SYSTEM,)),
    C("shock_rating", "Shock rating", "Mechanical", "text", applies_to=(SYSTEM,)),
    C("vibration_rating", "Vibration rating", "Mechanical", "text", applies_to=(SYSTEM,)),
    C("humidity_rating", "Humidity rating", "Mechanical", "text", applies_to=(SYSTEM,)),
    # --- Compliance / software / ecosystem --------------------------------
    C("certifications", "Certifications", "Compliance & software", "text", applies_to=(SYSTEM,), description="Comma-separated list as printed."),
    C("jetpack_version", "SDK / JetPack", "Compliance & software", "text"),
    C("application_domains", "Application domains", "Compliance & software", "text"),
    C("marketplace_listing", "Marketplace listing", "Compliance & software", "text", applies_to=(SYSTEM,)),
    C("partner_program", "Partner program", "Compliance & software", "text", applies_to=(SYSTEM,)),
    # --- Commercial (summary text) ---------------------------------------
    C("price_usd", "List price", "Commercial", "float", "USD", description="From summary text. Only one datasheet states a price."),
    C("lifecycle_until_year", "Lifecycle until", "Commercial", "int", "year", description="From summary text (e.g. 'until 2033')."),
    C("summary", "Datasheet summary", "Commercial", "text", description="The summary paragraph, verbatim."),
    # --- Provenance ------------------------------------------------------
    C("caveats", "Caveats for this product", "Provenance", "text", description="DERIVED from QA: warnings an agent must mention when quoting this row (datasheets disagree, dGPU-inflated TOPS, EOL, contradictions)."),
    C("source_file", "Source datasheet", "Provenance", "text", description="PDF file name. Per-value page numbers are in each cell comment and in the Specs sheet."),
    C("source_pages", "Pages", "Provenance", "text"),
]
COLUMN_BY_KEY = {c.key: c for c in COLUMNS}


@dataclass(frozen=True)
class Rule:
    aliases: tuple[str, ...]
    parser: str  # quantity | int | range | bool | text | dims | speed
    columns: tuple[str, ...]
    unit: str = ""


def _n(label: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", label.lower()).strip()


R = Rule
RULES: list[Rule] = [
    # Performance
    R(("Max AI Performance (TOPS)", "AI Performance", "AI Performance (INT8)", "INT8 TOPS", "Max AI Performance"), "quantity", ("ai_tops",), "TOPS"),
    R(("Max AI Performance, Super mode (TOPS)", "AI Performance (Super mode)"), "quantity", ("ai_tops_super",), "TOPS"),
    R(("AI Performance Basis",), "text", ("ai_perf_basis",)),
    R(("Max FP4 AI Performance (TFLOPS)", "FP4 TFLOPS", "FP4 Performance"), "quantity", ("fp4_tflops",), "TFLOPS"),
    R(("Max FP32 TFLOPS", "FP32 TFLOPS", "FP32 Performance"), "quantity", ("fp32_tflops",), "TFLOPS"),
    R(("Max FP32 TFLOPS, Super mode",), "quantity", ("fp32_tflops_super",), "TFLOPS"),
    R(("FP16 TFLOPS", "FP16 Performance"), "quantity", ("fp16_tflops",), "TFLOPS"),
    # Compute
    R(("CPU Cores", "CPU Core Count", "Number of CPU Cores"), "int", ("cpu_cores",)),
    R(("GPU CUDA Cores", "CUDA Cores", "GPU Cores"), "int", ("cuda_cores",)),
    R(("Tensor Cores", "GPU Tensor Cores"), "int", ("tensor_cores",)),
    R(("NVDLA Engines", "DLA Engines", "DLA Cores"), "int", ("nvdla_engines",)),
    R(("GPU Architecture", "GPU"), "text", ("gpu_architecture",)),
    # Memory
    R(("Memory", "System Memory", "RAM", "Memory Size", "DRAM"), "quantity", ("memory_gb",), "GB"),
    R(("Memory Type", "DRAM Type"), "text", ("memory_type",)),
    R(("Memory Bandwidth (GB/s)", "Memory Bandwidth"), "quantity", ("memory_bw_gbps",), "GB/s"),
    R(("Memory Bandwidth, Super mode (GB/s)",), "quantity", ("memory_bw_super_gbps",), "GB/s"),
    # Power
    R(("Power Envelope", "Module Power", "Power Range", "TDP", "Power Modes"), "range", ("power_min_w", "power_max_w"), "W"),
    R(("Power Envelope, Super mode",), "range", ("power_super_min_w", "power_super_max_w"), "W"),
    R(("Power Input", "DC Input", "Input Voltage", "Power Supply", "DC Input Voltage"), "range", ("input_voltage_min_v", "input_voltage_max_v"), "V"),
    R(("Max Power Consumption", "Power Consumption", "Max Power"), "quantity", ("max_power_consumption_w",), "W"),
    R(("PoE Standard",), "text", ("poe_standard",)),
    R(("PoE Total Power Budget (W)", "PoE Budget"), "quantity", ("poe_budget_w",), "W"),
    # Thermal
    R(("Max Operating Temp (device)", "Max Operating Temperature"), "quantity", ("op_temp_max_c",), "C"),
    R(("Min Operating Temp (device)", "Min Operating Temperature"), "quantity", ("op_temp_min_c",), "C"),
    R(("Operating Temperature", "Operating Temp", "Ambient Temperature"), "range", ("op_temp_min_c", "op_temp_max_c"), "C"),
    R(("Operating Temp Condition",), "text", ("op_temp_condition",)),
    R(("Module Max TTP Temperature", "TTP Max", "Max TTP Temperature"), "quantity", ("module_ttp_max_c",), "C"),
    R(("Module Max Junction Temperature", "Max Junction Temperature", "Tj Max"), "quantity", ("module_tj_max_c",), "C"),
    R(("Cooling", "Cooling Method", "Thermal Solution"), "text", ("cooling",)),
    # Identity
    R(("Device Type", "Product Type"), "text", ("device_type",)),
    R(("Manufacturer", "Vendor", "Brand"), "text", ("manufacturer",)),
    R(("Product Line", "Series", "Product Family"), "text", ("product_line",)),
    R(("Lifecycle Status", "Lifecycle", "Product Status"), "text", ("lifecycle_status",)),
    R(("Compute Modules", "Compute Module", "Supported Modules", "Module"), "text", ("compute_module",)),
    R(("Compute Module Families", "Module Family", "Supported Jetson Families"), "text", ("module_family",)),
    R(("Compute Platforms", "Compute Platform", "Platform"), "text", ("platform",)),
    # I/O
    R(("Ethernet Ports", "LAN Ports", "Ethernet"), "int", ("ethernet_ports",)),
    R(("Max Ethernet Speed", "Ethernet Speed"), "speed", ("ethernet_max_gbps",), "Gbps"),
    R(("SFP/QSFP Ports", "SFP Ports", "QSFP Ports"), "int", ("sfp_ports",)),
    R(("PoE",), "bool", ("poe",)),
    R(("PoE Port Count", "PoE Ports"), "int", ("poe_ports",)),
    R(("USB Ports", "USB"), "int", ("usb_ports",)),
    R(("MIPI Camera Inputs", "MIPI CSI-2", "CSI Camera Inputs", "Camera Inputs"), "int", ("mipi_csi_inputs",)),
    R(("GMSL Camera Inputs", "GMSL Inputs", "GMSL2"), "int", ("gmsl_inputs",)),
    R(("HDMI",), "bool", ("hdmi",)),
    R(("DisplayPort", "DP"), "bool", ("displayport",)),
    R(("CAN Bus", "CAN"), "bool", ("can_bus",)),
    R(("CAN Port Count", "CAN Ports"), "int", ("can_ports",)),
    R(("Serial COM", "Serial"), "bool", ("serial_com",)),
    R(("Serial Port Count", "COM Ports", "Serial Ports"), "int", ("serial_ports",)),
    R(("Digital IO", "Digital I/O", "GPIO"), "bool", ("digital_io",)),
    R(("Digital I/O Channels (Total)", "DIO Channels"), "int", ("dio_channels",)),
    R(("Digital Input Channels", "DI Channels"), "int", ("di_channels",)),
    R(("Digital Output Channels", "DO Channels"), "int", ("do_channels",)),
    R(("M.2 Slot",), "bool", ("m2_slot",)),
    R(("M.2 Slot Count",), "int", ("m2_slots",)),
    R(("M.2 Slots (Key / Size)", "M.2 Keys"), "text", ("m2_keys",)),
    R(("mPCIe", "Mini PCIe"), "bool", ("mpcie",)),
    R(("Mini-PCIe Slot Count", "mPCIe Slot Count"), "int", ("mpcie_slots",)),
    R(("PCIe Max Generation", "PCIe Generation"), "int", ("pcie_max_gen",)),
    R(("SD/TF Card", "microSD", "SD Card"), "bool", ("sd_card",)),
    R(("SIM Slot", "SIM"), "bool", ("sim_slot",)),
    # Connectivity
    R(("WiFi/Bluetooth", "Wi-Fi", "WiFi", "Wireless"), "bool", ("wifi_bt",)),
    R(("Cellular", "LTE/5G"), "text", ("cellular",)),
    # Storage
    R(("Onboard Storage", "Storage", "eMMC", "NVMe Storage"), "quantity", ("storage_gb",), "GB"),
    R(('2.5" Drive Bays', "Drive Bays"), "int", ("drive_bays_2_5in",)),
    # Mechanical
    R(("Form Factor", "Connector"), "text", ("form_factor",)),
    R(("Dimensions", "Dimension", "Size (W x D x H)", "Size"), "dims", ("length_mm", "width_mm", "height_mm"), "mm"),
    R(("Weight", "Net Weight"), "quantity", ("weight_g",), "g"),
    R(("IP Rating", "Ingress Protection"), "text", ("ip_rating",)),
    R(("Mounting Type", "Mounting"), "text", ("mounting",)),
    R(("Shock Rating", "Shock"), "text", ("shock_rating",)),
    R(("Vibration Rating", "Vibration"), "text", ("vibration_rating",)),
    R(("Humidity Rating", "Humidity"), "text", ("humidity_rating",)),
    # Compliance / software / ecosystem
    R(("Certifications", "Certification", "Compliance"), "text", ("certifications",)),
    R(("SDK Support", "JetPack", "Software"), "text", ("jetpack_version",)),
    R(("Application Domains", "Applications"), "text", ("application_domains",)),
    R(("Marketplace Listings",), "text", ("marketplace_listing",)),
    R(("Partner Programs",), "text", ("partner_program",)),
]

RULE_BY_ALIAS: dict[str, Rule] = {}
for _rule in RULES:
    for _alias in _rule.aliases:
        RULE_BY_ALIAS.setdefault(_n(_alias), _rule)


def rule_for(attribute: str) -> Rule | None:
    return RULE_BY_ALIAS.get(_n(attribute))
