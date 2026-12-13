# Extraction accuracy vs. independently labelled ground truth

- Products: **20**, fields per product: **89**, scored cells: **1775**
- **Cell accuracy: 100.0%** (value correct, or correctly left blank)
- Value recall: 100.0% (stated values the pipeline found and got right)
- Value precision: 100.0% (values the pipeline wrote that are right)
- Outcomes: 565 correct, 1210 correctly blank, 0 wrong, 0 missed, 0 invented, 5 enrichment (inherited/derived, not scored)

## Errors

None.

## Enrichment (not printed on that datasheet; filled from a linked datasheet)

- AI_Blox_Blox_MX1010_1: `gpu_architecture` = 'Maxwell' (inherited from Jetson Nano)
- Aetina_AIB_MN33_S1: `gpu_architecture` = 'Ampere' (inherited from Jetson Orin NX 16GB)
- Neousys_NRU_120S: `gpu_architecture` = 'Volta' (inherited from Jetson AGX Xavier 32GB)
- Seeed_Studio_reComputer_Industrial_J2012: `gpu_architecture` = 'Volta' (inherited from Jetson Xavier NX 16GB)
- Vecow_EAC_2100: `gpu_architecture` = 'Volta' (inherited from Jetson Xavier NX 16GB)

## Per field

| field | correct | correct blank | wrong | missed | invented |
|---|---|---|---|---|---|
| ai_tops | 15 | 5 | 0 | 0 | 0 |
| ai_tops_super | 5 | 15 | 0 | 0 | 0 |
| application_domains | 1 | 19 | 0 | 0 | 0 |
| can_bus | 5 | 15 | 0 | 0 | 0 |
| can_ports | 5 | 15 | 0 | 0 | 0 |
| cellular | 5 | 15 | 0 | 0 | 0 |
| certifications | 5 | 15 | 0 | 0 | 0 |
| compute_module | 4 | 16 | 0 | 0 | 0 |
| cooling | 4 | 16 | 0 | 0 | 0 |
| cpu_cores | 15 | 5 | 0 | 0 | 0 |
| cuda_cores | 15 | 5 | 0 | 0 | 0 |
| device_type | 15 | 5 | 0 | 0 | 0 |
| dgpu_support | 2 | 18 | 0 | 0 | 0 |
| di_channels | 2 | 18 | 0 | 0 | 0 |
| digital_io | 4 | 16 | 0 | 0 | 0 |
| dio_channels | 4 | 16 | 0 | 0 | 0 |
| displayport | 2 | 18 | 0 | 0 | 0 |
| do_channels | 2 | 18 | 0 | 0 | 0 |
| drive_bays_2_5in | 1 | 19 | 0 | 0 | 0 |
| ethernet_max_gbps | 7 | 13 | 0 | 0 | 0 |
| ethernet_ports | 5 | 15 | 0 | 0 | 0 |
| form_factor | 12 | 8 | 0 | 0 | 0 |
| fp16_tflops | 2 | 18 | 0 | 0 | 0 |
| fp32_tflops | 15 | 5 | 0 | 0 | 0 |
| fp32_tflops_super | 4 | 16 | 0 | 0 | 0 |
| fp4_tflops | 4 | 16 | 0 | 0 | 0 |
| functional_safety | 2 | 18 | 0 | 0 | 0 |
| gmsl_inputs | 1 | 19 | 0 | 0 | 0 |
| gpu_architecture | 15 | 0 | 0 | 0 | 0 |
| hdmi | 4 | 16 | 0 | 0 | 0 |
| height_mm | 6 | 14 | 0 | 0 | 0 |
| humidity_rating | 4 | 16 | 0 | 0 | 0 |
| input_voltage_max_v | 5 | 15 | 0 | 0 | 0 |
| input_voltage_min_v | 5 | 15 | 0 | 0 | 0 |
| ip_rating | 2 | 18 | 0 | 0 | 0 |
| jetpack_version | 3 | 17 | 0 | 0 | 0 |
| length_mm | 6 | 14 | 0 | 0 | 0 |
| lifecycle_status | 5 | 15 | 0 | 0 | 0 |
| lifecycle_until_year | 1 | 19 | 0 | 0 | 0 |
| m2_keys | 4 | 16 | 0 | 0 | 0 |
| m2_slot | 5 | 15 | 0 | 0 | 0 |
| m2_slots | 4 | 16 | 0 | 0 | 0 |
| manufacturer | 20 | 0 | 0 | 0 | 0 |
| marketplace_listing | 4 | 16 | 0 | 0 | 0 |
| max_power_consumption_w | 2 | 18 | 0 | 0 | 0 |
| memory_bw_gbps | 14 | 6 | 0 | 0 | 0 |
| memory_bw_super_gbps | 3 | 17 | 0 | 0 | 0 |
| memory_gb | 19 | 1 | 0 | 0 | 0 |
| memory_type | 15 | 5 | 0 | 0 | 0 |
| mipi_csi_inputs | 2 | 18 | 0 | 0 | 0 |
| module_family | 20 | 0 | 0 | 0 | 0 |
| module_tj_max_c | 5 | 15 | 0 | 0 | 0 |
| module_ttp_max_c | 7 | 13 | 0 | 0 | 0 |
| mounting | 3 | 17 | 0 | 0 | 0 |
| mpcie | 3 | 17 | 0 | 0 | 0 |
| mpcie_slots | 3 | 17 | 0 | 0 | 0 |
| nvdla_engines | 10 | 10 | 0 | 0 | 0 |
| op_temp_condition | 4 | 16 | 0 | 0 | 0 |
| op_temp_max_c | 6 | 14 | 0 | 0 | 0 |
| op_temp_min_c | 6 | 14 | 0 | 0 | 0 |
| part_number | 1 | 19 | 0 | 0 | 0 |
| partner_program | 5 | 15 | 0 | 0 | 0 |
| pcie_max_gen | 2 | 18 | 0 | 0 | 0 |
| platform | 20 | 0 | 0 | 0 | 0 |
| poe | 5 | 15 | 0 | 0 | 0 |
| poe_budget_w | 1 | 19 | 0 | 0 | 0 |
| poe_ports | 4 | 16 | 0 | 0 | 0 |
| poe_standard | 4 | 16 | 0 | 0 | 0 |
| power_max_w | 15 | 5 | 0 | 0 | 0 |
| power_min_w | 14 | 6 | 0 | 0 | 0 |
| power_super_max_w | 4 | 16 | 0 | 0 | 0 |
| power_super_min_w | 4 | 16 | 0 | 0 | 0 |
| price_usd | 1 | 19 | 0 | 0 | 0 |
| product_category | 20 | 0 | 0 | 0 | 0 |
| product_line | 5 | 15 | 0 | 0 | 0 |
| product_name | 20 | 0 | 0 | 0 | 0 |
| sd_card | 2 | 18 | 0 | 0 | 0 |
| serial_com | 4 | 16 | 0 | 0 | 0 |
| serial_ports | 4 | 16 | 0 | 0 | 0 |
| sfp_ports | 1 | 19 | 0 | 0 | 0 |
| shock_rating | 5 | 15 | 0 | 0 | 0 |
| sim_slot | 5 | 15 | 0 | 0 | 0 |
| storage_gb | 5 | 15 | 0 | 0 | 0 |
| tensor_cores | 11 | 9 | 0 | 0 | 0 |
| usb_ports | 5 | 15 | 0 | 0 | 0 |
| vibration_rating | 5 | 15 | 0 | 0 | 0 |
| weight_g | 5 | 15 | 0 | 0 | 0 |
| width_mm | 6 | 14 | 0 | 0 | 0 |
| wifi_bt | 4 | 16 | 0 | 0 | 0 |
