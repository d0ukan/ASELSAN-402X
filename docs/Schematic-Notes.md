# Schematic notes - ASELGATE_4021 R04

Full technical notes of the schematic, by sheet. The sheets carry only short notes; the calculations, datasheet references, design reasons and requirement / task IDs are here. Note numbers are the ones used in the project records (for example "Power note 12"). Requirements and decisions: `Project-README.md`; revision summary: `REVISION-HISTORY.md`.

## Cover (page 1)

### Revision history by task

| Rev | Date | Task | Revision history - change |
|---|---|---|---|
| R01 | 2026-11-30 | HW-001 | First schematic, G0 REQ-1 |
| R01 | 2026-11-30 | user | D2 input TVS fitted; U1 alternate TI LM2596SX-3.3 |
| R01 | 2026-11-30 | HW-004 | G0 REQ-2 rework: REQ-11 port 2 (J5, R5), L1 100uH + C3/C4 ripple fix, C15, C13/C14, FC1, F1 |
| R01 | 2026-11-30 | HW-007 | G0.5 PCB-1: code ASELGATE_4021, CHASSIS_GND (J1 SH, H1-H4) + R6 0R bond, title block + logo |
| R01 | 2026-11-30 | HW-010 | J1/F1/J2-J4 footprints from drawings, F1 -> EATS BLX-A, v1.57 title block |
| R01 | 2026-11-30 | HW-021 | v1.64 sheet order: Cover, Contents, TOP LEVEL (hier. ports), PCB 3D render; no electrical change |
| R01 | 2026-11-30 | HW-025 | LAY-06 test groups: GND probe pads TP8 (UART) and TP9 (radio) added on GND |
| R01 | 2026-11-30 | HW-027 | G0 REQ-3: buck U1 LMR51420 1.1 MHz (L1 3.3uH, C3-C5 22uF, C16, C17, R7/R8); D3 removed |
| R01 | 2026-11-30 | HW-026 | PCB shrink re-layout, buck routed; note 7 C11/C13, U1 alt text, U1 lib fp TSOT-23-6 |
| R02 | 2026-11-30 | HW-045 | Assembled options: ESP32-C3-MINI-1 + USB-C/LDO (p.7, p.4), ATGM336H + u.FL (p.8); variants |
| R02 | 2026-11-30 | HW-048 | REQ-16 GPS via ESP32 (GPIO4/3/10, R20 bypass), review fixes, project ASELGATE_4021 |
| R02 | 2026-12-01 | HW-052 | REQ-17 OLED (p.9): J8 socket + M2 holes, M4, I2C GPIO0/1, R23/R24, C28/C29; M3/W1 |
| R02 | 2026-12-09 | HW-068 | R20/R21 value 0R (DNP by variant/DNP flags); cover: table fit, R02 3D render |
| R03 | 2026-12-13 | HW-073 | REQ-18 OLED removed (p.9); REQ-19 default Full-assembled; REQ-21 R25-R33, FB1 isolation |
| R03 | 2026-12-13 | HW-074 | REQ-20: sockets J2/J3/J4 fitted (JLC) in the default Full-assembled variant |
| R03 | 2026-12-13 | HW-079 | PCB 84.75 x 64.00 mm routed (OLED area removed); cover: R03 3D render |
| R03 | 2026-12-13 | HW-080 | yATÖLYE (REQ-22) in the schematic title blocks and on the cover |
| R03 | 2026-12-13 | HW-083 | PCB silk only: R13 / R14 / D7 refs, REMOVE FOR MODULE labels; copper unchanged |
| R03 | 2026-12-14 | HW-086 | REQ-23 F1 = 1206 PTC 0.5 A (FC1 / 5x20 holder removed); REQ-25 TP4-TP9, TP12 removed |
| R03 | 2026-12-14 | HW-087 | PCB 84.75 x 57.10 mm routed (REQ-24 shrink, F1 PTC, TP / LED rows); cover: R03 3D render |

### Other cover text

R03: ESP32-C3-MINI-1 + USB-C and ATGM336H-5N + u.FL assembled; module footprints kept, removable isolation parts per block (REQ-21)

PCB 3D render, angled view (R03 layout, Full-assembled variant, perspective) source: Review/R03/ ASELGATE_4021-R03_PCB-3D-cover.png Update after the PCB review PASS and on every revision (SCH-15).

## Contents (page 2)

| Sheet | Sheet name | Content |
|---|---|---|
| 1 | Cover | Logo, project name, code / revision / variant, designer, PCB 3D render (angled), revision history |
| 2 | Contents | This sheet list, board description, general notes, assembly variants |
| 3 | TOP LEVEL | Block diagram: one sheet symbol per block, interface nets, power flow, power tree |
| 4 | Power | F1 PTC, D1, TVS D2, LMR51420 buck U1 -> +3V3, LED D4; USB D7/D8 + LDO U5 |
| 5 | RS232 & Modules | SP3232E U2 (2 ch), GPS socket J4, SuperMini J2/J3, LEDs D5/D6, R20 GPS bypass |
| 6 | Connector & Test | J1 DA-15 radio, J5 RS232 port 2, CHASSIS_GND + R6 bond, H1-H4, test pads, M1/M2 |
| 7 | ESP32 (assembled) | U3 ESP32-C3-MINI-1, USB-C J6 + ESD U4, SW1/SW2; R03: R25-R31 isolation |
| 8 | GNSS (assembled) | U6 ATGM336H-5N, antenna bias R19/L2, pi match, u.FL J7, M3/W1; R03: FB1, R32/R33 isolation |

### Board

ASELGATE_4021-R04 GPS Modul - AselGate APRS iGate carrier for the ASELSAN 4021 radio (DB15 option port). REQ-16: GPS NMEA -> ESP32-C3 GPIO4; ESP32 GPIO3 -> radio RS232 RX; radio RS232 TX -> ESP32 GPIO5 (APRS iGate); ESP32 GPIO10 -> GPS RX; RS232 port 2 on J5. R03 default: ESP32-C3-MINI-1 U3 + USB-C (p.7) and ATGM336H-5N U6 + u.FL (p.8) assembled; SuperMini (J2/J3) / GY-NEO6MV2 (J4) sockets fitted too (REQ-20). Without ESP32: R20 bypass.

### General notes

**1.** Hobby profile, cost first, JLCPCB PCBA, 2 layers, all parts top side.

**2.** Fields: MPN, Manufacturer, LCSC, JLC_Type, Alt_MPN, Alt_LCSC, Alt_DropIn, Lifecycle, Stock, Checked, Datasheet.

**3.** Programming: assembled U3 via J6 USB-C (native USB, BOOT/RESET; USB and radio may be connected together, OR-ed supply on p.4); a hand-fitted SuperMini via its own USB-C (radio power off while its USB is in use).

**4.** RF: module antennas (GNSS patch, 2.4 GHz PCB antennas) + assembled GNSS 50 ohm line to u.FL J7 (RF-B).

**5.** Net names (SCH-09): one name per net. Power rails are power symbols (VIN_RAW, VIN, +3V3, GND, CHASSIS_GND; R03 local rails +3V3_ESP behind R25 and +3V3_GNSS behind FB1). Inter-sheet signals use hierarchical ports, named on TOP LEVEL: RADIO_TX_232, RADIO_RX_232, RS232_TX2, RS232_RX2; ESP_RX, ESP_TX2, ESP_RX2, ESP_TX, GPS_TX, GPS_RX keep RS232 & Modules sheet names (ports to p.7 / p.8). U3_IOx / U6_TXD / U6_RXD = local (isolated) side.

**6.** One differential pair: USB_D+/- -> USB_ESD_D+/- -> ESP_D+/-, USB 2.0 FS, 90 ohm nominal, net class USB (p.7); RF: GNSS_ANT / GNSS_RF_IN net class RF, 50 ohm GCPW (p.8).

**7.** Unlabelled ground symbols = net GND.

**8.** REMOVE FOR MODULE (REQ-21): U3 block R25-R31 (before plugging a SuperMini), U6 block FB1 R32 R33 (before plugging a GY-NEO6MV2). Then the assembled part is unpowered and off every shared net. Caution: a plugged SuperMini powered from its own USB is a second 3V3 source; U5 LDO (J6 USB-C) still feeds +3V3.

### PCBA variants

PCBA VARIANTS (KiCad 10 design variants; default = Full-assembled = release target, REQ-19)

- Full-assembled (default): U3 + U6 blocks incl. isolation parts + sockets J2/J3/J4 assembled (REQ-20)
- FULL_MOD : sockets J2/J3/J4 fitted, user plugs M1 SuperMini / M2 GY-NEO6MV2; p.7/p.8 parts + D7/D8/C21/U5/C22 DNP
- ESP_ASM : U3 block + USB-C + LDO assembled, J2/J3 DNP; GPS module on the J4 socket (U6 block DNP)
- GPS_ASM : U6 block + u.FL assembled, J2/J3 fitted, J4 DNP; ESP32 SuperMini on the J2/J3 sockets (U3 block DNP)
- GPSONLY_MOD : GY-NEO6MV2 on J4, no ESP32 (J2/J3 DNP), R20 GPS -> radio bypass FITTED
- GPSONLY_ASM : U6 block assembled, no ESP32, J4 DNP, R20 FITTED. R20 is DNP in all variants with an ESP32.
- C25/C26 (RF pi shunts) and R21 (MAX-M10S VCC_IO) DNP in every variant. Never fit both options of one function.

## TOP LEVEL (page 3)

### Interface nets (SCH-09: one name per net)

| Net | Connection |
|---|---|
| RADIO_TX_232 | J1-7 radio TX (RS232) -> U2 R1IN (ch1 RX) |
| RADIO_RX_232 | U2 T1OUT (ch1 TX) -> J1-15 radio RX (RS232) |
| RS232_TX2 | U2 T2OUT (ch2 TX) -> J5-1 port 2 TX out |
| RS232_RX2 | J5-2 port 2 RX in -> U2 R2IN (ch2 RX) |
| VIN_RAW | power symbol: J1-2 SW 13.2 V -> F1 PTC fuse |
| VIN | power symbol: after D1 -> U1 (VIN, EN), D2, C1/C15/C16/C2, TP1 |
| +3V3 | power symbol: U1 (+ U5 USB LDO) -> U2, J4, J2/J3, R25 -> +3V3_ESP (U3), FB1 -> +3V3_GNSS (U6), LEDs, TP2 |
| VBUS | power symbol (R02): J6 USB-C -> U4, D7 -> U5 LDO (assembled ESP32 option) |
| ESP_RX/TX2/RX2 | U2 R1OUT / T2IN / R2OUT \<-> SuperMini J3 or U3 GPIO5/6/7 via R28-R30 (one fitted) |
| ESP_TX | ESP32 GPIO3 (J2 IO3 / U3 via R26) -> U2 T1IN (ch1 TX), R2 pull-up (REQ-16) |
| GPS_TX | J4 pin 3 or U6 TXD via R32 -> ESP32 GPIO4 (J2 IO4 / U3 via R27), D5; R20 (DNP) -> T1IN |
| GPS_RX | ESP32 GPIO10 (J3 IO10 / U3 via R31) -> J4 pin 2 or U6 RXD via R33 (R22 pull-up on U6 side) |
| GND / CHASSIS_GND | power symbols: common ground / J1 shell + H1-H4, bonded by R6 0R |

### Power tree (SCH-03)

DB15-2 SW 13.2 V (11-15 V, radio limit 1 A) -> F1 PTC 0.5 A -> D1 SS34 -> VIN (10.45-14.65 V), D2 SMAJ18A TVS

VIN -> U1 LMR51420YDDCR (2 A rated, 1.1 MHz), L1 3.3 uH, Cout 3x22 uF -> +3V3 3.267 V nominal, ripple \< 10 mVpp, worst-case DC 3.166..3.404 V within REQ-02 +-5 %; internal 4 ms soft start, no sequencing needed

+3V3 loads: ESP32-C3 (SuperMini or U3 MINI-1) \<= 350 mA peak (Wi-Fi TX), GPS: NEO-6M module ~50 mA or U6 ATGM336H \< 26 mA + active antenna \<= 50 mA (limit; typ 10-20 mA), VCC 3.3 V +-10 %; SP3232E ~1 mA + RS232 loads 2 x ~1.5 mA, LEDs 3 x 0.6 mA -> ~0.43 A peak, ~0.18 A avg (one ESP32 + one GPS)

Margin: regulator 2 A, L1 Isat 6 A vs ~1.0 A peak incl. ripple. Input ~0.2 A peak at 11 V (eta >= 80 %).

R02 USB: J6 VBUS 5 V (D8 TVS) -> D7 SS34 -> U5 AP2112K-3.3 (600 mA, ~0.3 A continuous thermal) -> +3V3, source-only OR with U1 (Power notes 11-17).

### Drawing legend and block contents

- TOP LEVEL - BLOCK DIAGRAM (one sheet symbol per functional sheet)
- Solid wires = interface nets through sheet pins (hierarchical ports); the net name is the global label on the link. Dashed arrows = power flow; rails connect through global power symbols on each sheet (SCH-10), not through ports. Cover and Contents (top right) are documentation sheets without ports (pages 1 and 2).
- U3 ESP32-C3-MINI-1, J6 USB-C + U4 ESD, SW1 RESET / SW2 BOOT, straps R9-R12, TP10/TP11 (USB LDO U5: Power) removable: R25 3V3, R26-R31 signals
- U6 ATGM336H-5N, R19/L2 antenna bias, R18/C25/C26 pi, J7 u.FL, R21/R22 removable: FB1 VCC, R32/R33 TXD/RXD
- J1 DA-15 male (radio option port): pin 2 SW 13.2 V, 7 TX, 15 RX, 1 GND J5 RS232 port 2 (TX, RX, GND) R6 0R GND-CHASSIS_GND bond, H1-H4 TP1-TP3 (VIN, 3V3, GND); M1/M2 BOM items
- F1 0.5 A PTC fuse -> D1 SS34 -> VIN D2 SMAJ18A input TVS U1 LMR51420 1.1 MHz buck -> +3V3 (\<= 0.5 A; L1 3.3 uH, C3-C5 3x22 uF) D4 power LED
- U2 SP3232E RS232 transceiver @ 3.3 V ch1: ESP32 GPIO3 -> radio RX (GPS via ESP32 GPIO4), radio TX -> GPIO5 ch2: ESP32 GPIO6/7 \<-> J5 port 2 J4 GY-NEO6MV2 socket J2/J3 ESP32-C3 SuperMini sockets D5 GPS / D6 RADIO data LEDs
- +3V3 and VIN also reach the test pads TP2 / TP1 on Connector & Test; GND is common to all sheets.
- VIN_RAW (power)
- +3V3 (power)

## Power (page 4)

### NOTES (power) - buck designed per TI LMR51420 datasheet SLUSEF6C (Nov 2022); section / table / equation numbers given

**1.** F1 resettable PTC 1206 (REQ-23): Ihold 0.5 A / Itrip 1.0 A @ 25 C, 30 V (Jinrui datasheet: 25 C data only). Input ~0.19 A at 11 V (3V3 \<= 0.5 A peak, eta >= 80 %). Derating 0.35 A @ 60 C / 0.31 A @ 70 C / 0.25 A @ 85 C is from the alternate BHFUSE BSMD1206-050-30V (C883126) datasheet. Not a fast trip: seconds to minutes near 1 A (\<= 0.1 s only at 8 A); it protects the board / cable against shorts. The radio's 1 A output limit (DB15-2) relies on the radio's own protection. R1max 1 ohm.

**2.** D1 series Schottky = cheapest reverse-polarity protection (1 basic part). Drop ~0.35 V + F1 \<= 0.2 V -> U1 VIN 10.45..14.65 V.

**3.** D2 SMAJ18A input TVS (user decision 2026-11-30), pin 1 = K on VIN, after D1. 18 V standoff > 15 V max; 29.2 V clamp \< U1 VIN 36 V operating / 38 V abs max (7.1, 7.3); C15/C16 50 V, C1 35 V.

**4.** U1 LMR51420YDDCR (Y = 1.1 MHz, PFM at light load, Table 5). EN tied to VIN (Table 6-1, 8.3.3: allowed, EN \<= VIN+0.3 V always met); no UVLO divider: internal UVLO 3.89..4.5 V (7.5) \<\< 10.45 V min. CBOOT C17 100 nF X7R 50 V (8.3.5, 9.2.2.7). CIN C15+C16 2x10 uF/50 V X5R (~4 uF each at 15 V) + C2 100 nF at U1 pins 3/1 (9.2.2.6: >= 4.7 uF, 2x Vin rating, +0.1 uF); C1 100 uF electrolytic = bulk / cable damping (9.3). No feed-forward cap (internal compensation, none in the datasheet).

**5.** FB divider (Eq. 3 / 9): VOUT = VREF x (1 + RFBT/RFBB) = 0.6 V x (1 + 120k/27k) = 3.267 V (R7/R8 1 % E24, JLC Basic). VREF 0.591..0.609 V (7.5); PFM regulation -1.5/+2.5 % (7.6, includes VREF); divider ratio with 1 % parts +-1.63 %. Worst-case DC: 3.267 x 0.985 x 0.984 = 3.166 V .. 3.267 x 1.025 x 1.016 = 3.404 V vs REQ-02 3.135..3.465 V: PASS (31 / 61 mV margin). Set point below 3.30 V on purpose to centre the asymmetric PFM band (100k/22.1k: 3.454 V high). RFBT 120k is just above the 10..100k recommendation (8.3.2), far below the 1 MOhm limit; divider current 22 uA.

**6.** L1 3.3 uH (Table 9-2: 1.1 MHz, 3.3 V). Eq. 10 at VIN 15 V: dIL = 3.3 x (15-3.3) / (15 x 3.3u x 1.1M) = 0.71 App, KIND = 0.71 / 2 A = 0.36 (0.2..0.6, 9.2.2.4); worst (L -20 %, 0.95 MHz) 1.03 App; peak at 0.5 A load 0.86..1.02 A. Isat 6 A > HS peak current limit max 5.1 A (7.5) as 9.2.2.4 requires -> no saturation at short / hiccup. ton_min (Eq. 6): VIN_MAX without foldback = 3.3 / (1.25 MHz x 70 ns) = 37.7 V > 29.2 V clamp; Eq. 7: VIN_MIN = 4.1 V.

**7.** COUT C3-C5 3x22 uF/25 V X5R 0805 (~13 uF each at 3.3 V = ~39 uF; Table 9-2: 2x10 uF). Ripple (Eq. 12/13): 0.71 / (8 x 1.1M x 39u) = 2 mV + 0.71 A x ~3 mOhm = 2 mV -> \< 5 mVpp (worst 1.03 App: \< 8 mVpp); PFM \< 10 mVpp. Load step 0.3 A (ESP32-C3 Wi-Fi TX), Eq. 14: dV = 4 x 0.3 / (1.1M x 39u) = 28 mV (~21 mV with C11/C13 at the modules). Worst DC + step + ripple: 3.166 - 0.021 - 0.004 = 3.141 V .. 3.404 + 0.025 = 3.429 V: inside +-5 % (verify on scope).

**8.** Efficiency / thermal: estimate 80..88 % at 12 V, 0.1..0.5 A (Fig. 7-3 class). Worst loss 1.65 W x (1/0.8 - 1) = 0.41 W at 0.5 A peak (~0.1 W at 0.15 A average); 2-layer RthJA ~80 C/W (7.4 note) -> Tj \<= 70 + 33 = 103 C \< 125 C (9.4.1). Input ripple 0.5 A x D(1-D) / (f x 8 uF) = 11 mVpp; CIN RMS 0.22 A.

**9.** Layout (9.4 / PCB notes SCH-16): C2, C15, C16 at U1 pins 3/1 with top-side GND; small SW copper; R7/R8 at U1 pin 4, FB trace away from SW / L1; COUT GND returned close to U1 pin 1.

**10.** DUAL SUPPLY WARNING (F-205/HW002-F08, accepted): disconnect radio power (DB15) while the ESP32-C3 SuperMini USB-C is connected. The module LDO output and this 3V3 rail are tied together (no OR-ing diode). Silkscreen warning at PCB. With VIN = 0 the 3V3 rail back-feeds VIN through the U1 high-side body diode (~2.7 V \< UVLO, U1 stays off).

### NOTES (USB power path, REQ-13) - assembled ESP32 option (DNP in FULL_MOD / GPS_ASM / GPSONLY_\*)

**11.** Why not VBUS -> diode -> buck VIN: LMR51420 VIN UVLO rising is up to 4.5 V (SLUSEF6C 7.5); USB VBUS min 4.75 V at the host (4.4 V at the device after cable drop) minus 0.3-0.45 V Schottky = 3.95-4.45 V -> buck would not start reliably. A separate LDO from VBUS is used instead.

**12.** Topology: two SOURCE-ONLY regulators in parallel on +3V3 (LMR51420 in PFM cannot sink; AP2112 cannot sink), each input isolated: D7 SS34 stops +3V3 / U5 body diode feeding the USB host; D1 stops VIN feeding the radio. USB only: U5 supplies +3V3; U1 back-feeds VIN through its HS body diode (~2.6 V \< UVLO, U1 off, D1 blocks). Radio only: U1 supplies; +3V3 lifts VBUS_D to ~3.2 V through U5 in reverse (EN = VBUS_D stays high, U5 in reverse dropout, no regulation); D7 is reverse-biased -> toward J6 VBUS / a host only the SS34 reverse leakage flows (\<= 0.5 mA at 25 C, more when hot): REQ-13 'no back-feed' holds to leakage level. Both: the higher regulator (3.25-3.35 V LDO vs 3.17-3.40 V buck) carries the load, the other idles; no current path between USB VBUS and DB15 in either direction. Switching either source causes no 3V3 gap.

**13.** U5 headroom: VIN = 4.4 V - 0.45 V (D7 at 0.4 A) = 3.95 V min; AP2112 dropout \<= 0.4 V at 0.6 A -> 3.3 V OK at 0.41 A peak (ESP32 TX + GNSS + SP3232E). Thermal (AP2112 DS: SOT-25 184 C/W): 0.41 A continuous at 4.65 V in = 0.55 W -> ~100 K rise (thermal shutdown 160 C) -> continuous USB-only load limit ~0.3 A at 25 C ambient; Wi-Fi TX peaks are short (avg ~0.15 A -> 0.2 W, +37 K). USB 2.0: 100 mA unconfigured / 500 mA configured; the ESP32-C3 USB-Serial-JTAG does not request 500 mA -> most hosts allow it, a strict host may limit it.

**14.** AP2112 foldback: 50 mA short current at VOUT = 0; a USB-only cold start must ramp +3V3 (C3-C5, C22 ~70 uF + module/U6 load) through the foldback region. Inrush at plug-in: +3V3 caps and, via the U1 body diode, the VIN caps (~0.6 mC total) exceed the USB 10 uF / 50 uC guideline; limited by the U5 current limit (hobby use).

**15.** D8 SMF5.0A clamps VBUS hot-plug ringing (cable L + C21 ceramic) toward AP2112 VIN abs max 6.5 V (D8 breakdown 6.4-7.0 V, then -0.3 V over D7); confirm on the scope. U4 VBUS pin is ESD only.

**16.** BRING-UP CHECKS (REQ-13): (a) USB-only cold start with the J4 GPS module or U6: +3V3 rises monotonic, ESP32 boots; (b) VBUS at U5 VIN on hot-plug (scope, \< 6.5 V); (c) sustained Wi-Fi TX + GNSS on USB only: U5 case temperature, no thermal shutdown; (d) VBUS current at enumeration (host limit); (e) radio only, USB cable to an unpowered host: J6 VBUS voltage / current (D7 leakage, bleed R if needed).

**17.** FULL_MOD / GPS_ASM (SuperMini): D7/D8/C21/U5/C22 DNP; SuperMini USB back-feed rule (note 10) applies. Default Full-assembled with a SuperMini plugged by hand (R25-R31 removed): U5 may stay (source-only, note 12).

### Titles and labels of the earlier drawing

- POWER INPUT & PROTECTION
- 3V3 BUCK REGULATOR (TI LMR51420, 1.1 MHz synchronous)
- POWER LED
- Unlabelled ground symbols = net GND.
- USB 5 V -> 3V3 LDO (assembled ESP32 option, REQ-13)

## RS232 & Modules (page 5)

### NOTES (RS232 / modules)

**1.** Channel 1 RX: DB15-7 radio TX (RS232) -> R1IN -> R1OUT (TTL) -> ESP32-C3 GPIO5 (UART RX). R1IN has internal ~5k pull-down: with radio absent R1OUT idles high. With ESP32 absent R1OUT drives only D6.

**2.** Channel 1 TX (R02, REQ-16): GPS TX (NMEA 9600, J4.3 or U6) -> GPS_TX -> ESP32 GPIO4 (UART RX); ESP32 GPIO3 (UART TX) -> ESP_TX -> T1IN -> T1OUT -> DB15-15 radio RX. ESP32 GPIO10 -> GPS_RX -> GPS RX (J4.2 / U6) for GPS configuration. R2 10k holds T1IN at idle mark while the ESP32 boots or is absent. R20 0R (DNP) bridges GPS_TX -> T1IN ONLY in variants without an ESP32 (GPSONLY_\*); never fitted with an ESP32 (two drivers). Firmware: the ESP32-C3 has 2 HW UARTs; radio RX (GPIO5) + radio TX (GPIO3), GPS (GPIO4/10) and port 2 (GPIO6/7) need 3 -> one link runs as a software UART at 9600 baud. GPIO20/21 (U0) stay free (boot log).

**3.** Channel 2 = RS232 port 2 on J5 (REQ-11): ESP32 GPIO6 (UART TX) -> T2IN -> T2OUT -> J5-1 TX; J5-2 RX -> R2IN -> R2OUT -> ESP32 GPIO7 (UART RX). R5 10k holds T2IN high (GPIO6 high-Z at reset, absent in variant A) -> port 2 idles at mark. R2IN internal ~5k pull-down. C6-C9 = 0.1uF for 3.0-3.6 V VCC.

**4.** Data LEDs sink from the idle-high TTL line through 2.2k: off at idle, blink on data, ~0.6 mA load when low.

**5.** ESP32-C3 SuperMini is fed on its 3V3 pin from this board's buck; its 5V pin is NOT connected. R03: J2/J3/J4 fitted by default with U3 / U6 (HW-074); plug a module only after removing its REMOVE FOR MODULE parts (REQ-21). Do not power the radio side while USB-C is plugged in (dual supply). Antenna end of module at board edge.

**6.** C13/C14 decouple the GPS socket supply (HW002-F04); C11/C12 the ESP32 socket supply.

**7.** SuperMini (local shop A0755) seen from component side, USB-C up: J2 5V..IO0 = RIGHT row, J3 IO5..IO21 = LEFT row, 15.24 mm apart (per sources, confirm on received part); antenna end opposite USB-C. GPS: Robotistan 12028.

### Titles and labels of the earlier drawing

- RS232 TRANSCEIVER - SP3232E (MAX3232 pin-compatible) @ 3.3 V
- GPS MODULE SOCKET (GY-NEO6MV2, user-supplied)
- ESP32-C3 SUPERMINI SOCKETS (user-supplied; USB-C up: J3 left, J2 right)
- to DB15-15 (radio RX)
- from DB15-7 (radio TX)
- port 2 -> J5 (REQ-11)

## Connector & Test (page 6)

### NOTES

**1.** J1 shell (SH), J6 USB-C shell (ESP32 sheet, HW-093) and H1-H4 (M3 PTH) on CHASSIS_GND = perimeter ring (G0.5 PCB-1); R6 0R bonds it to GND at one point (the only GND-CHASSIS_GND bond).

**2.** Unused DB15 pins 3-6, 8-14 not connected. VIN_RAW = DB15-2 before fuse (power symbol, PWR_FLAG here).

**3.** TP1-TP3, TP10, TP11 (REQ-25): 1.5x1.5 mm SMD probe pads, top side, no BOM line. J1 / J5 pins are the RS232 probe points.

**4.** M1/M2 are BOM-only placeholders for the user-supplied modules (variants FULL_MOD / GPS_ASM / ESP_ASM / GPSONLY_MOD).

**5.** J5 RS232 levels (+-5.5 V); port 2 idles at mark when ESP32 absent (GPSONLY_\*). J5 TX/RX are board-side names: a PC / USB-RS232 adapter needs a null-modem (TX\<->RX crossover) cable (F-302).

### Titles and labels of the earlier drawing

- RADIO CONNECTOR J1 - DA-15 male (to radio option port via 1:1 M/F cable)
- TEST PADS
- MECHANICAL / USER-SUPPLIED MODULES
- RS232 PORT 2 - J5 (REQ-11)
- R6 = single-point GND-CHASSIS_GND bond near J1, removable
- \<- pin 2 = SW 13.2 V
- \<- pin 7 = RS232 TX from radio
- \<- pin 15 = RS232 RX into radio
- Test group: TP1 VIN, TP2 3V3, TP3 GND (GND of the group), TP10 TX0 / TP11 RX0 (ESP32 page)
- 1 TX out / 2 RX in / 3 GND (board side; PC needs null-modem TX\<->RX crossover)

## ESP32 (assembled) (page 7)

### REMOVE FOR MODULE (silkscreen list U3 block):

R25 R26 R27 R28 R29 R30 R31

Remove these 7 parts before plugging an ESP32-C3 SuperMini into J2/J3: U3 is then unpowered and has no link to +3V3 or any shared net (no back-feed through its I/O ESD diodes). All U3 strap / EN pull-ups sit on +3V3_ESP behind R25. USB-C J6 / U4 / D7 / D8 / U5 LDO may stay: J6 then only feeds +3V3 through U5 (source-only OR, Power note 12); remove D7 to disable it.

### NOTES (assembled ESP32, REQ-12/REQ-13) - ESP32-C3-MINI-1 datasheet v2.2 (Espressif)

**1.** U3 fitted in the default Full-assembled and ESP_ASM; SuperMini sockets J2/J3 in FULL_MOD / GPS_ASM (or by hand after removing R25-R31, REQ-20/21); no ESP32 in GPSONLY_\*. U3 uses the SuperMini GPIOs: GPIO5 = UART RX from R1OUT (ESP_RX), GPIO6/7 = port 2 TX2/RX2 (REQ-11), GPIO4 = UART RX from the GPS (GPS_TX), GPIO3 = UART TX -> T1IN radio RX (ESP_TX), GPIO10 = GPS RX (GPS_RX, REQ-16). 3 serial links on 2 HW UARTs -> one is a software UART (9600). GPIO20/21 free (boot log). U3 reaches the shared nets only through R26-R31 and +3V3 only through R25 (REQ-21). GPIO0/GPIO1 unused (NC).

**2.** Strapping (DS 4, Table 4-3): GPIO9 R10 10k pull-up + SW2 BOOT to GND (0 = download); GPIO8 R11 10k pull-up (must be 1 for download); GPIO2 R12 10k pull-up (recommended). EN: R9 10k + C20 1 uF (DS 9) + SW1 RESET.

**3.** Programming / debug: native USB-Serial-JTAG on GPIO18 (D-) / GPIO19 (D+) via J6 USB-C; hold BOOT, tap RESET for download mode. U0TXD/U0RXD (boot log) on TP10/TP11. CC1/CC2 5.1k Rd each = USB device, 5 V only.

**4.** U4 USBLC6-2SC6 at the connector (ESD on D+/D-/VBUS); J6 shell (SH) on CHASSIS_GND (ring; GND only via R6, HW-093). USB pair segments USB_D+/-, USB_ESD_D+/-, ESP_D+/- = net class USB (diff pair, 90 ohm nominal).

**5.** VBUS powers the board through D7 + U5 LDO (+ D8 TVS) on the Power sheet (REQ-13, notes 11-16 there); radio and USB may be connected together (no back-feed beyond D7 leakage).

**6.** Antenna: U3 antenna end at a board edge, copper keep-out both layers (footprint zone), no parts/traces under the antenna; RS232 and buck away from the antenna (RF-B, PCB notes).

### Titles and labels of the earlier drawing

- ESP32-C3-MINI-1 (assembled by default; J2/J3 sockets fitted too - plug a SuperMini only after REMOVE FOR MODULE)
- USB-C (device, USB 2.0 FS) + ESD
- RESET / EN (RC 10k / 1uF)
- REMOVABLE ISOLATION - REMOVE FOR MODULE (REQ-21)
- U3 side -> shared nets; all 0R 0603 (C21189), next to U3
- R15/R16 0R (D-/D+ series)
- USB D+/D- pair: USB 2.0 Full Speed 12 Mbit/s, 90 ohm diff nominal, net class USB (DIF-08: FS, \< 50 mm -> coupled pair, no controlled impedance)

## GNSS (assembled) (page 8)

### REMOVE FOR MODULE (silkscreen list U6 block):

FB1 R32 R33

Remove these 3 parts before plugging a GY-NEO6MV2 into J4: U6 is then unpowered and has no link to +3V3 or GPS_TX / GPS_RX. VCC_RF / antenna bias (R19, L2, J7) is fed from U6 itself: no other path.

### NOTES (assembled GNSS, REQ-14) - ZHONGKEWEI ATGM336H-5NR32 user manual v1.0 (2020-07-30)

**1.** U6 fitted in the default Full-assembled, GPS_ASM, GPSONLY_ASM; GY-NEO6MV2 on J4 in FULL_MOD / ESP_ASM / GPSONLY_MOD (or by hand after removing FB1 / R32 / R33, REQ-20/21). REQ-16: U6 TXD -> GPS_TX -> ESP32 GPIO4 (like J4 pin 3); ESP32 GPIO10 -> GPS_RX -> U6 RXD (like J4 pin 2), R22 idles RXD high. Without ESP32 (GPSONLY_\*) R20 bridges GPS_TX to T1IN. Never two drivers on GPS_TX.

**2.** VCC = +3V3_GNSS behind FB1 + C23 10 uF / C24 100 nF (ref. 2.7.1; ripple \< 50 mVpp, 2.8). R17 / R22 / R21 on +3V3_GNSS too, so removing FB1 / R32 / R33 leaves U6 unpowered and off every shared net (REQ-21). VBAT (pin 6) tied to VCC: no backup battery (REQ-14). Pin 7 reserved on the ATGM336H -> floating; R21 (DNP) would feed VCC_IO for an unverified u-blox MAX-M10S alternate only. VCC 3.3 V +-10 % (ZKW 2.4).

**3.** ON/OFF (pin 5, active-low shutdown) held high by R17; nRESET (pin 9) open (manual: leave floating if unused); 1PPS (pin 4) open (REQ-25, no probe pad). Pins 13/15/18 reserved, 16/17 = RXD1/TXD1 (2nd UART, unused) - all open.

**4.** Antenna bias: module VCC_RF (pin 14, 3.3 V) has an internal 50 mA short-circuit limit and open/short detection (GPTXT ANTENNA OK/OPEN/SHORT) - this is the REQ-14 limiter. R19 10R = bias enable / sense only -> C27 bypass -> L2 27 nH choke -> antenna side of the RF line -> J7 centre pin. Passive antennas also work (DC-open patch: no current; DC-shorted antenna: remove R19). RF_IN is DC-blocked inside the module (ref. 2.7.1 feeds VCC_RF straight into RF_IN through 47 nH; L2 = 27 nH because 47 nH is above its SRF at L1).

**5.** RF-07 pi network C26 / R18 0R / C25 (shunts DNP) next to J7; 50 ohm GCPW from J7 to U6 pin 11, solid GND below, via fence; keep the buck (SW node, L1) and the ESP32 antenna away. RF not measured (RF-09).

### Titles and labels of the earlier drawing

- ATGM336H-5N GNSS (assembled by default; J4 socket fitted too - plug a GY-NEO6MV2 only after REMOVE FOR MODULE)
- ACTIVE-ANTENNA BIAS + RF (50 ohm) -> u.FL
- NMEA 9600 -> ESP32 GPIO4 (REQ-16; R20 bypass to T1IN only without ESP32); shared with J4 pin 3 / pin 2
- 50 ohm GCPW: 1.2 mm / 0.2 mm gap on 1.6 mm FR-4 (est.), as short as possible (\< 10 mm), RF-03..07
- USER-SUPPLIED ANTENNA (Full-assembled / GPS_ASM / GPSONLY_ASM)
