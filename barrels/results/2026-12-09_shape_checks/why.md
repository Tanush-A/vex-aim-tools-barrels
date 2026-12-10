# What each rule removes, box by box (looking only; made by why.py from census.jsonl)

```text

== s2: reasons on labelled barrels in scope, by group
  half-hidden: {'outline_at_decoy': 12}
  in a row: {'outline_at_decoy': 4}
  alone: {'outline_at_decoy': 2}
  cut: {'outline_at_decoy': 18}

== s3: reasons on labelled barrels in scope, by group
  half-hidden: {'runs_on': 4, 'layout': 10}
  in a row: {'runs_on': 11, 'layout': 9}
  alone: {'layout': 2, 'runs_on': 5}
  cut: {'layout': 27}

== s23: reasons on labelled barrels in scope, by group
  half-hidden: {'runs_on': 4, 'soft': 6}
  in a row: {'runs_on': 11, 'soft': 3}
  alone: {'soft': 3, 'runs_on': 5}
  cut: {'soft': 24}

== half-hidden barrels s2 removes
both_abpgray_occl_02 [366, 123, 422, 181] window / overhead / mixed W 55 L 0.24 0.47 R 0.35 0.54 base 0.57 0.75 su/sl 0.74 0.74 today found
campus_light_clutter_02 [475, 122, 522, 174] window / overhead / mixed W 51 L 0.12 0.38 R 0.25 0.35 base 0.75 0.82 su/sl 0.46 0.60 today found
lampcool6_ottoman_clutter_01 [541, 129, 613, 202] lamp 6 W 67 L 0.25 0.38 R 0.46 0.50 base 0.35 0.78 su/sl 0.28 0.29 today found
lampcool6_ottoman_occl_02 [225, 125, 286, 192] lamp 6 W 61 L 0.58 0.72 R 0.44 0.49 base 0.37 0.66 su/sl 0.62 0.22 today missed
lampcool6_wood_occl_01 [212, 121, 256, 166] lamp 6 W 47 L 0.38 0.54 R 0.26 0.40 base 0.35 0.64 su/sl 0.63 0.57 today missed
lampmid3_glass_core_01 [143, 112, 182, 152] lamp 3 W 39 L 0.43 0.55 R 0.52 0.65 base 0.76 0.89 su/sl 0.93 0.76 today found
lampmid3_wood_occl_01 [212, 121, 256, 166] lamp 3 W 47 L 0.50 0.51 R 0.29 0.36 base 0.29 0.58 su/sl 0.55 0.51 today missed
lampmid6_ottoman_clutter_01 [541, 129, 613, 202] lamp 6 W 67 L 0.23 0.40 R 0.48 0.57 base 0.28 0.64 su/sl 0.30 0.05 today found
lampmid6_ottoman_occl_02 [225, 125, 286, 192] lamp 6 W 61 L 0.61 0.64 R 0.39 0.41 base 0.42 0.64 su/sl 0.67 0.25 today missed
lampwarm6_ottoman_clutter_01 [541, 129, 613, 202] lamp 6 W 67 L 0.16 0.31 R 0.46 0.64 base 0.16 0.63 su/sl 0.55 -0.08 today found
window_glass_core_01 [143, 112, 182, 152] window / overhead / mixed W 39 L 0.57 0.62 R 0.54 0.82 base 0.76 0.79 su/sl 0.95 0.61 today found
window_light_cluster_01 [361, 117, 400, 163] window / overhead / mixed W 45 L 0.40 0.59 R 0.58 0.69 base 0.56 0.83 su/sl 0.29 0.17 today missed

== barrels in a row s3 removes
lampcool3_wood_core_01 [180, 130, 239, 195] lamp 3 touching ['runs_on'] layout 0.84 su/sl 0.92 0.65 hw 0.86 agree 0.32 reach 0.88 0.69 above 0.99 0.88 sides 0.89 0.44 top m -0.40
lampcool3_wood_touch_02 [170, 129, 232, 196] lamp 3 touching ['runs_on'] layout 0.89 su/sl 0.81 0.86 hw 1.09 agree 0.02 reach 0.69 0.62 above 0.78 0.52 sides 0.70 0.48 top m -0.06
lampcool6_wood_core_01 [180, 130, 239, 195] lamp 6 touching ['runs_on'] layout 0.86 su/sl 0.92 0.87 hw 1.01 agree 0.36 reach 0.81 0.81 above 0.99 0.99 sides 0.89 0.50 top m -0.35
lampcool6_wood_occl_04 [182, 130, 241, 186] lamp 6 half-hidden ['layout'] layout 0.24 su/sl 0.72 0.47 hw 1.97 agree 12.58 reach 0.00 0.00 above 0.99 1.00 sides 0.70 0.41 top m -0.70
lampmid3_ottoman_core_01 [155, 166, 280, 311] lamp 3 touching ['layout'] layout 0.17 su/sl 0.01 -0.04 hw 1.75 agree 0.53 reach - 0.00 above 0.03 0.04 sides 0.12 0.37 top m -0.07
lampmid3_ottoman_touch_01 [198, 129, 262, 198] lamp 3 touching ['layout'] layout 0.11 su/sl 0.33 0.05 hw 1.85 agree - reach - - above 0.07 0.00 sides 0.13 0.44 top m 0.28
lampmid3_ottoman_touch_01 [324, 128, 389, 199] lamp 3 touching ['layout'] layout 0.24 su/sl 0.39 0.24 hw 2.11 agree - reach - - above 0.03 0.00 sides 0.41 0.76 top m 0.36
lampmid3_wood_core_01 [180, 130, 239, 195] lamp 3 touching ['runs_on'] layout 0.88 su/sl 0.92 0.90 hw 0.94 agree 0.15 reach 0.75 0.69 above 0.99 0.88 sides 0.91 0.41 top m -0.38
lampmid6_wood_core_01 [180, 130, 239, 195] lamp 6 touching ['runs_on'] layout 0.90 su/sl 0.93 0.72 hw 1.01 agree 0.26 reach 0.88 0.75 above 0.99 0.97 sides 0.91 0.47 top m -0.35
lampmid6_wood_occl_04 [178, 128, 238, 186] lamp 6 half-hidden ['runs_on', 'layout'] layout 0.16 su/sl 0.77 0.31 hw 1.97 agree 12.73 reach 0.00 0.00 above 0.80 0.98 sides 0.76 0.34 top m -0.61
lampwarm3_wood_core_01 [180, 130, 239, 195] lamp 3 touching ['runs_on'] layout 0.91 su/sl 0.89 0.88 hw 1.06 agree 0.01 reach 0.69 0.75 above 0.99 0.95 sides 0.93 0.46 top m -0.44
lampwarm3_wood_occl_04 [178, 128, 238, 186] lamp 3 half-hidden ['layout'] layout 0.13 su/sl 0.59 0.25 hw 2.31 agree 35.90 reach 0.00 0.00 above 0.94 0.90 sides 0.55 0.14 top m -0.69
lampwarm6_wood_core_01 [180, 130, 239, 195] lamp 6 touching ['runs_on'] layout 0.84 su/sl 0.88 0.75 hw 1.13 agree 0.16 reach 0.56 0.69 above 0.99 0.99 sides 0.91 0.46 top m -0.38
lampwarm6_wood_occl_04 [178, 128, 238, 186] lamp 6 half-hidden ['runs_on'] layout 0.38 su/sl 0.73 0.35 hw 1.14 agree 20.08 reach 0.00 0.00 above 0.98 0.98 sides 0.67 0.41 top m -0.64
lampwarm6_wood_touch_02 [170, 129, 232, 196] lamp 6 touching ['runs_on'] layout 0.96 su/sl 0.87 0.80 hw 0.89 agree 0.01 reach 0.75 1.00 above 0.49 0.28 sides 0.81 0.36 top m -0.10
window_abpwhite_occlx_10 [99, 118, 148, 168] window / overhead / mixed half-hidden ['layout'] layout 0.00 su/sl 0.45 -0.01 hw 2.66 agree 8.99 reach 0.00 0.00 above 0.19 0.01 sides 0.79 0.35 top m 0.11
window_abpwhite_occlx_11 [86, 141, 174, 230] window / overhead / mixed touching ['runs_on'] layout 0.88 su/sl 0.59 0.36 hw 1.02 agree 0.03 reach 0.86 0.67 above 0.49 0.54 sides 0.76 0.84 top m -0.20
window_abpwhite_occlx_11 [99, 117, 147, 169] window / overhead / mixed half-hidden ['layout'] layout 0.05 su/sl 0.73 0.02 hw 1.77 agree 3.82 reach 0.00 0.00 above 0.02 0.11 sides 0.43 0.47 top m 0.16
window_light_cluster_01 [361, 117, 400, 163] window / overhead / mixed half-hidden ['layout'] layout 0.20 su/sl 0.29 0.17 hw 0.68 agree 4.08 reach 0.00 0.00 above 0.00 0.03 sides 0.40 0.58 top m -0.72

== half-pass boxes (clean, in scope): every box with its decisions
today both_abpgray_neg_02 [437, 101, 474, 143] nothing lozenges m2 0.01 layout 0.67 soft 0.60 {'s2': [], 's3': [], 's23': []}
R1 both_abpgray_neg_02 [437, 102, 474, 141] nothing lozenges m2 0.00 layout 0.88 soft 0.69 {'s2': [], 's3': [], 's23': []}
N10S1 both_abpgray_neg_02 [437, 102, 474, 139] nothing lozenges m2 0.06 layout 0.94 soft 0.79 {'s2': [], 's3': [], 's23': []}
today lampcool3_wood_clutter_01 [373, 104, 416, 146] found  m2 0.20 layout 0.64 soft 0.82 {'s2': [], 's3': [], 's23': []}
R1 lampcool3_wood_clutter_01 [376, 105, 416, 146] found  m2 0.16 layout 0.67 soft 0.78 {'s2': [], 's3': [], 's23': []}
N10S1 lampcool3_wood_clutter_01 [376, 105, 416, 146] found  m2 0.16 layout 0.67 soft 0.78 {'s2': [], 's3': [], 's23': []}
today lampcool3_wood_core_01 [0, 168, 137, 299] found  m2 -0.04 layout 0.41 soft 0.40 {'s2': ['outline_at_decoy'], 's3': [], 's23': []}
today lampmid3_bathtile_edge_01 [0, 127, 31, 195] found  m2 0.65 layout 0.75 soft 0.87 {'s2': [], 's3': [], 's23': []}
today lampmid3_bathtile_occl_02 [351, 104, 378, 138] found  m2 0.33 layout 0.84 soft 0.92 {'s2': [], 's3': [], 's23': []}
R1 lampmid3_bathtile_occl_02 [350, 104, 378, 138] found  m2 0.34 layout 0.81 soft 0.90 {'s2': [], 's3': [], 's23': []}
N10S1 lampmid3_bathtile_occl_02 [349, 104, 378, 138] found  m2 0.30 layout 0.80 soft 0.90 {'s2': [], 's3': [], 's23': []}
today lampmid3_ottoman_clutter_01 [305, 142, 400, 232] found  m2 0.31 layout 0.85 soft 0.92 {'s2': [], 's3': [], 's23': []}
R1 lampmid3_ottoman_clutter_01 [305, 141, 400, 231] found  m2 0.30 layout 0.76 soft 0.88 {'s2': [], 's3': [], 's23': []}
today lampmid3_wood_clutter_01 [233, 115, 289, 167] found  m2 0.18 layout 0.87 soft 0.92 {'s2': [], 's3': [], 's23': []}
R1 lampmid3_wood_clutter_01 [233, 115, 289, 167] found  m2 0.18 layout 0.87 soft 0.92 {'s2': [], 's3': [], 's23': []}
today lampmid3_wood_core_01 [0, 171, 103, 305] found  m2 -0.05 layout 0.48 soft 0.42 {'s2': ['outline_at_decoy'], 's3': [], 's23': []}
today lampmid3_wood_core_01 [329, 104, 372, 145] found  m2 0.30 layout 0.72 soft 0.86 {'s2': [], 's3': [], 's23': []}
R1 lampmid3_wood_core_01 [329, 105, 372, 145] found  m2 0.30 layout 0.72 soft 0.86 {'s2': [], 's3': [], 's23': []}
today lampmid6_bathtile_edge_01 [0, 127, 31, 195] found  m2 0.66 layout 0.88 soft 0.94 {'s2': [], 's3': [], 's23': []}
today lampmid6_bathtile_occl_02 [355, 102, 393, 141] off  m2 0.19 layout 0.42 soft 0.70 {'s2': [], 's3': [], 's23': []}
R1 lampmid6_bathtile_occl_02 [355, 102, 393, 140] off  m2 0.17 layout 0.68 soft 0.80 {'s2': [], 's3': [], 's23': []}
today lampmid6_glass_neg_02 [548, 105, 582, 142] nothing jar m2 -0.06 layout 0.59 soft 0.47 {'s2': ['outline_at_decoy'], 's3': [], 's23': []}
R1 lampmid6_glass_neg_02 [548, 105, 582, 142] nothing jar m2 -0.06 layout 0.59 soft 0.47 {'s2': ['outline_at_decoy'], 's3': [], 's23': []}
N10S1 lampmid6_glass_neg_02 [548, 105, 582, 142] nothing jar m2 -0.06 layout 0.59 soft 0.47 {'s2': ['outline_at_decoy'], 's3': [], 's23': []}
today lampmid6_glass_occl_02 [554, 106, 596, 145] nothing jar m2 -0.02 layout 0.56 soft 0.50 {'s2': ['outline_at_decoy'], 's3': [], 's23': []}
N10S1 lampmid6_glass_occl_02 [556, 106, 599, 145] nothing jar m2 -0.06 layout 0.62 soft 0.48 {'s2': ['outline_at_decoy'], 's3': [], 's23': []}
today lampmid6_ottoman_clutter_01 [277, 114, 332, 163] found  m2 0.33 layout 0.86 soft 0.93 {'s2': [], 's3': [], 's23': []}
R1 lampmid6_ottoman_clutter_01 [277, 114, 332, 163] found  m2 0.33 layout 0.86 soft 0.93 {'s2': [], 's3': [], 's23': []}
today lampmid6_ottoman_occl_02 [225, 128, 286, 192] found  m2 -0.02 layout 0.83 soft 0.64 {'s2': ['outline_at_decoy'], 's3': [], 's23': []}
R1 lampmid6_ottoman_occl_02 [225, 127, 286, 192] found  m2 -0.02 layout 0.83 soft 0.64 {'s2': ['outline_at_decoy'], 's3': [], 's23': []}
N10S1 lampmid6_ottoman_occl_02 [225, 127, 286, 192] found  m2 -0.02 layout 0.83 soft 0.64 {'s2': ['outline_at_decoy'], 's3': [], 's23': []}
today lampmid6_wood_core_01 [0, 170, 102, 289] off  m2 0.02 layout 0.56 soft 0.55 {'s2': [], 's3': [], 's23': []}
R1 lampmid6_wood_core_01 [0, 169, 103, 289] off  m2 0.02 layout 0.57 soft 0.56 {'s2': [], 's3': [], 's23': []}
N10S1 lampmid6_wood_core_01 [0, 169, 103, 289] off  m2 0.02 layout 0.57 soft 0.56 {'s2': [], 's3': [], 's23': []}
today lampwarm3_wood_core_01 [0, 158, 102, 306] found  m2 0.06 layout 0.52 soft 0.58 {'s2': [], 's3': [], 's23': []}
today lampwarm3_wood_clutter_01 [373, 104, 416, 145] found  m2 0.34 layout 0.79 soft 0.90 {'s2': [], 's3': [], 's23': []}
R1 lampwarm3_wood_clutter_01 [373, 105, 416, 146] found  m2 0.18 layout 0.81 soft 0.88 {'s2': [], 's3': [], 's23': []}
N10S1 lampwarm3_wood_clutter_01 [376, 107, 412, 146] found  m2 0.22 layout 0.79 soft 0.89 {'s2': [], 's3': [], 's23': []}
today lampwarm6_bathtile_edge_01 [0, 125, 32, 195] found  m2 0.51 layout 0.87 soft 0.94 {'s2': [], 's3': [], 's23': []}
today lampwarm6_bathtile_occl_02 [352, 104, 384, 139] found  m2 -0.25 layout 0.54 soft 0.27 {'s2': ['outline_at_decoy'], 's3': [], 's23': ['soft']}
R1 lampwarm6_bathtile_occl_02 [352, 104, 384, 139] found  m2 -0.25 layout 0.54 soft 0.27 {'s2': ['outline_at_decoy'], 's3': [], 's23': ['soft']}
N10S1 lampwarm6_bathtile_occl_02 [348, 104, 379, 139] found  m2 0.41 layout 0.55 soft 0.78 {'s2': [], 's3': [], 's23': []}
today lampwarm6_glass_neg_02 [550, 106, 580, 147] nothing jar m2 -0.04 layout 0.52 soft 0.46 {'s2': ['outline_at_decoy'], 's3': [], 's23': []}
R1 lampwarm6_glass_neg_02 [550, 106, 580, 146] nothing jar m2 -0.10 layout 0.68 soft 0.46 {'s2': ['outline_at_decoy'], 's3': [], 's23': []}
N10S1 lampwarm6_glass_neg_02 [550, 106, 591, 145] nothing jar m2 0.08 layout 0.64 soft 0.67 {'s2': [], 's3': [], 's23': []}
today lampwarm6_glass_occl_02 [541, 105, 575, 147] nothing jar m2 0.04 layout 0.89 soft 0.75 {'s2': [], 's3': [], 's23': []}
R1 lampwarm6_glass_occl_02 [541, 105, 575, 143] nothing jar m2 -0.04 layout 0.85 soft 0.62 {'s2': ['outline_at_decoy'], 's3': [], 's23': []}
N10S1 lampwarm6_glass_occl_02 [541, 105, 575, 143] nothing jar m2 -0.04 layout 0.85 soft 0.62 {'s2': ['outline_at_decoy'], 's3': [], 's23': []}
today lampwarm6_ottoman_occl_02 [225, 127, 282, 192] found  m2 0.14 layout 0.81 soft 0.83 {'s2': [], 's3': [], 's23': []}
R1 lampwarm6_ottoman_occl_02 [225, 127, 282, 192] found  m2 0.14 layout 0.81 soft 0.83 {'s2': [], 's3': [], 's23': []}
N10S1 lampwarm6_ottoman_occl_02 [225, 127, 282, 192] found  m2 0.14 layout 0.81 soft 0.83 {'s2': [], 's3': [], 's23': []}
today lampwarm6_ottoman_touch_01 [188, 128, 261, 201] found  m2 0.48 layout 0.83 soft 0.92 {'s2': [], 's3': [], 's23': []}
today lampwarm6_ottoman_touch_01 [268, 128, 330, 196] found  m2 0.25 layout 0.86 soft 0.93 {'s2': [], 's3': [], 's23': []}
R1 lampwarm6_ottoman_touch_01 [188, 128, 261, 200] found  m2 0.51 layout 0.86 soft 0.93 {'s2': [], 's3': [], 's23': []}
R1 lampwarm6_ottoman_touch_01 [268, 128, 330, 196] found  m2 0.25 layout 0.86 soft 0.93 {'s2': [], 's3': [], 's23': []}
N10S1 lampwarm6_ottoman_touch_01 [188, 128, 261, 195] found  m2 0.37 layout 0.86 soft 0.93 {'s2': [], 's3': [], 's23': []}
N10S1 lampwarm6_ottoman_touch_01 [266, 128, 330, 196] found  m2 0.22 layout 0.90 soft 0.95 {'s2': [], 's3': [], 's23': []}
today window_black_cluster_01 [353, 129, 418, 197] found  m2 0.67 layout 0.95 soft 0.97 {'s2': [], 's3': [], 's23': []}
R1 window_black_cluster_01 [353, 129, 418, 197] found  m2 0.67 layout 0.95 soft 0.97 {'s2': [], 's3': [], 's23': []}
today window_black_held_01 [0, 134, 46, 211] found  m2 0.33 layout 0.26 soft 0.63 {'s2': [], 's3': [], 's23': []}
R1 window_black_held_01 [0, 133, 46, 202] found  m2 0.77 layout 0.91 soft 0.96 {'s2': [], 's3': [], 's23': []}
today window_glass_occlx_16 [331, 103, 369, 138] nothing tin m2 -0.03 layout 0.91 soft 0.66 {'s2': ['outline_at_decoy'], 's3': [], 's23': []}
R1 window_glass_occlx_16 [331, 103, 369, 138] nothing tin m2 -0.03 layout 0.91 soft 0.66 {'s2': ['outline_at_decoy'], 's3': [], 's23': []}
N10S1 window_glass_occlx_16 [330, 102, 368, 138] nothing tin m2 -0.03 layout 0.91 soft 0.67 {'s2': ['outline_at_decoy'], 's3': [], 's23': []}

== patch boxes (clean, in scope)
lampcool3_wood_occl_01 [213, 119, 256, 167] found det2 m2 0.04 layout 0.54 {'s2': [], 's3': [], 's23': []}
lampcool6_bathtile_neg_02 [533, 113, 577, 159] nothing det2 m2 0.27 layout 0.57 {'s2': [], 's3': [], 's23': []}
lampcool6_ottoman_close_01 [224, 235, 474, 480] found det1 m2 0.05 layout 0.12 {'s2': [], 's3': ['layout'], 's23': ['soft']}
lampmid3_ottoman_clutter_01 [87, 147, 171, 240] found stage12 m2 0.36 layout 0.99 {'s2': [], 's3': [], 's23': []}
lampmid3_ottoman_clutter_01 [301, 136, 376, 176] second det3 m2 -0.08 layout 0.24 {'s2': ['outline_at_decoy'], 's3': ['layout'], 's23': ['soft']}
lampmid3_ottoman_clutter_01 [327, 140, 400, 224] off det2 m2 0.59 layout 0.71 {'s2': [], 's3': [], 's23': []}
lampmid6_wood_occl_01 [212, 118, 255, 167] found det2 m2 -0.01 layout 0.59 {'s2': ['outline_at_decoy'], 's3': [], 's23': []}
lampwarm3_wood_held_01 [102, 336, 508, 480] found det1 m2 - layout - {'s2': [], 's3': [], 's23': []}
lampwarm3_wood_occl_04 [183, 149, 261, 241] found det2 m2 0.63 layout 0.89 {'s2': [], 's3': [], 's23': []}
lampwarm6_wood_clutter_01 [234, 115, 283, 166] found stage12 m2 0.15 layout 0.92 {'s2': [], 's3': [], 's23': []}
window_black_close_02 [0, 131, 48, 200] found stage12 m2 0.75 layout 0.88 {'s2': [], 's3': [], 's23': []}
window_black_close_02 [17, 126, 74, 185] found stage12 m2 0.25 layout 0.88 {'s2': [], 's3': [], 's23': []}
window_black_cluster_01 [210, 124, 259, 184] found det2 m2 0.14 layout 0.72 {'s2': [], 's3': [], 's23': []}
window_black_cluster_01 [261, 119, 306, 172] found stage12 m2 0.07 layout 0.85 {'s2': [], 's3': [], 's23': []}
window_black_cluster_01 [353, 129, 418, 197] found stage12 m2 0.67 layout 0.95 {'s2': [], 's3': [], 's23': []}
window_black_held_01 [16, 126, 72, 183] found stage12 m2 0.06 layout 0.95 {'s2': [], 's3': [], 's23': []}
window_black_held_01 [102, 331, 514, 480] found det1 m2 - layout - {'s2': [], 's3': [], 's23': []}
```
