# Conveyor color sorting on SIMATIC S7-1200 (SIS 2)

Control program for a color-sorting conveyor, written for a CPU 1214C DC/DC/DC in TIA Portal V20 and tested in S7-PLCSIM. Green objects go left, red pass straight to the center box, blue go right, unknown colors are not diverted.

| File | Content |
|---|---|
| [`SIS2_ColorSorting.scl`](SIS2_ColorSorting.scl) | External source: `DB_Params`, `DB_Process`, `FC_Color_Classify` (SCL) and `FB_Sort_Sequence` (SCL: 8-state sequence, 4 TON timers, 4 CTU counters, latched process faults) |
| [`PLC_Tags.xlsx`](PLC_Tags.xlsx) | PLC tag table for import into TIA Portal |

`FC_Safety` (LAD) and `FC_Outputs` (FBD) are graphical blocks and are shown in the report.

**Import:** Project tree → PLC_1 → External source files → Add new external file → select the `.scl` file → right-click → *Generate blocks from source*.

All ten test scenarios (start, green / blue / red / unknown object, transport jam, arm return timeout, E-stop, motor overload, box overfilling) gave the expected results. Full report: [`files/reports/Siemens_S7-1200_Color_Sorting_SIS2.pdf`](../../files/reports/Siemens_S7-1200_Color_Sorting_SIS2.pdf)

Project page: https://zhanads25.github.io/portfolio/plc-color-sorting/
