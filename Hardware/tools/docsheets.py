"""Cover, Contents and TOP LEVEL sheets for ASELGATE_4021-R01 (HW-021, template v1.64, SCH-14/SCH-15).

Positions follow Hardware-Library/sheet-templates/README.md "Cover, Contents and TOP LEVEL": A4 landscape, drawing
area 277 x 190 mm inside the 10 mm border (origin X0, Y0 below). Free graphics are in mm; wires, labels and sheet
symbols on TOP LEVEL are in 1.27 mm grid units like the block sheets.
"""
import os
from schgen import sheet_symbol, mtext, mline, mrect, mimage

X0, Y0, AW, AH = 10.0, 10.0, 277.0, 190.0      # drawing area inside the border
CX = X0 + AW / 2                               # horizontal centre of the drawing area

# HW-099 (user): one short row per revision; the task-by-task table and all long notes are in docs/Schematic-Notes.md
REV_HISTORY = [  # (rev, date, change) - newest last
    ("R01", "2026-11-30", "First design: plug-in modules, RS232 port 2, 3V3 buck supply"),
    ("R02", "2026-12-09", "On-board ESP32-C3 + USB-C and GPS as assembly options, GPS through the ESP32"),
    ("R03", "2026-12-14", "On-board ESP32-C3 and GPS as default, no OLED, PTC fuse, smaller board"),
    ("R04", "2026-12-25", "GPS socket pin order corrected, stronger ground, clearer labels"),
    ("R05", "2026-12-27", "Ground vias moved out of the logo"),
]

CONTENTS = [  # (page, sheet name, content)
    ("1", "Cover", "Project, 3D view, revision history"),
    ("2", "Contents", "Sheet list, board description, assembly variants"),
    ("3", "TOP LEVEL", "Block diagram, interface nets, power tree"),
    ("4", "Power", "Input protection, 3V3 buck, USB 5 V LDO, power LED"),
    ("5", "RS232 & Modules", "RS232 transceiver, GPS and SuperMini sockets, data LEDs"),
    ("6", "Connector & Test", "Radio connector J1, RS232 port 2 (J5), test pads, mounting holes"),
    ("7", "ESP32 (assembled)", "ESP32-C3-MINI-1, USB-C, RESET / BOOT"),
    ("8", "GNSS (assembled)", "ATGM336H-5N, antenna supply, u.FL connector"),
]

VARIANTS = [  # (variant, ESP32, GPS, note)
    ("Full-assembled (default)", "U3 on board", "U6 on board", "Sockets J2/J3/J4 also fitted"),
    ("FULL_MOD", "SuperMini on J2/J3", "GY-NEO6MV2 on J4", ""),
    ("ESP_ASM", "U3 on board", "GY-NEO6MV2 on J4", ""),
    ("GPS_ASM", "SuperMini on J2/J3", "U6 on board", ""),
    ("GPSONLY_MOD", "none", "GY-NEO6MV2 on J4", "R20 fitted"),
    ("GPSONLY_ASM", "none", "U6 on board", "R20 fitted"),
]


def mtable(g, rows, cols, ty, rh, size):
    """Ruled table at mm positions: cols = column x positions + right edge; the first row is the bold header."""
    for r in range(len(rows) + 1):
        g.append(mline([(cols[0], ty + r * rh), (cols[-1], ty + r * rh)]))
    for c in cols:
        g.append(mline([(c, ty), (c, ty + rh * len(rows))]))
    for r, row in enumerate(rows):
        for c, cell in enumerate(row):
            if cell:
                g.append(mtext(cell, cols[c] + 1.5, ty + r * rh + rh / 2, size, bold=(r == 0), v="center"))
    return ty + rh * len(rows)


def cover(cv, tb, repo, here):
    g = cv.extra
    # logo box 40 x 25 mm at 5,5
    img, _ = mimage(os.path.join(here, "DOU-02-Logo.png"), X0 + 5 + 20, Y0 + 5 + 12.5, 40, 25)
    g.append(img)
    g.append(mtext(tb["title"], CX, Y0 + 45, 8, bold=True, h="center", v="center"))
    g.append(mtext("%s   Rev %s   Variant Full-assembled (+ 5 PCBA variants, p.2)" % (tb["comments"][0], tb["rev"]), CX, Y0 + 57, 4,
                   h="center", v="center"))
    g.append(mtext("%s   |   %s   |   %s" % (tb["comments"][2], tb["company"], tb["date"]), CX, Y0 + 65, 3, h="center", v="center"))
    # 3D render, centred between the project lines and the revision table
    bx1, by1, bx2, by2 = CX - 65, Y0 + 73, CX + 65, Y0 + 157
    g.append(mrect(bx1, by1, bx2, by2))
    render = os.path.join(repo, "Review", "R05", "ASELGATE_4021-R05_PCB-3D-cover.png")       # HW-117
    img, (iw, ih) = mimage(render, CX, (by1 + by2) / 2, 126, by2 - by1 - 4)
    g.append(img)
    # revision history, bottom left; right edge x 174 = 13 mm left of the title block (HW-068)
    rh = 4.5                                   # HW-117: five revisions in the space under the picture
    mtable(g, [("Rev", "Date", "Change")] + REV_HISTORY, [X0 + 5, X0 + 17, X0 + 40, X0 + 164],
           Y0 + AH - 3 - rh * (len(REV_HISTORY) + 1), rh, 1.7)
    return iw, ih


def contents(ct):
    g = ct.extra
    g.append(mtext("CONTENTS", X0 + 5, Y0 + 6, 2.5, bold=True))
    y = mtable(g, [("Sheet", "Sheet name", "Content")] + CONTENTS, [X0 + 5, X0 + 23, X0 + 73, X0 + AW - 5], Y0 + 13, 6.0, 2.5)
    g.append(mtext("BOARD", X0 + 5, y + 8, 2.5, bold=True))
    g.append(mtext("APRS iGate and GPS board for the ASELSAN 4021 radio, connected to the radio option port (DA-15).\n"
                   "An ESP32-C3 reads the GPS, sends the position to the radio and receives the radio data over RS232.\n"
                   "Power comes from the radio or from USB-C.", X0 + 5, y + 13.5, 2))
    g.append(mtext("ASSEMBLY VARIANTS", X0 + 5, y + 31, 2.5, bold=True))
    y = mtable(g, [("Variant", "ESP32", "GPS", "Note")] + VARIANTS, [X0 + 5, X0 + 60, X0 + 105, X0 + 150, X0 + 215], y + 37, 5.5, 2)
    g.append(mtext("Full technical notes: docs/Schematic-Notes.md", X0 + 5, y + 6, 2))


# TOP LEVEL interface nets: (name, shape at the Connector & Test sheet, shape at the RS232 & Modules sheet, y grid)
LINKS = [("RADIO_RX_232", "input", "output", 60), ("RADIO_TX_232", "output", "input", 64),
         ("RS232_TX2", "input", "output", 68), ("RS232_RX2", "output", "input", 72)]


def top_level(s, cv, ct, pw, it, cn, root_uuid, es=None, gn=None):
    U = 1.27
    s.text("BLOCK DIAGRAM", 12, 15, 2, True)
    s.text("Solid lines = signals, dashed arrows = power.", 12, 19, 1.27)
    extra = [sheet_symbol(cv, 172, 14, 14, 5, root_uuid), sheet_symbol(ct, 190, 14, 14, 5, root_uuid)]
    # functional blocks, power flowing left to right: Connector & Test -> Power -> RS232 & Modules
    CNX, PWX, ITX, BY = 24, 92, 160, 36
    extra.append(sheet_symbol(cn, CNX, BY, 40, 40, root_uuid,
                              [(n, a, "R", y) for n, a, b, y in LINKS]))
    extra.append(sheet_symbol(pw, PWX, BY, 40, 20, root_uuid))
    # (name, shape on RS232 & Modules, shape on ESP32 (assembled), y on RS232 & Modules, y on ESP32 (assembled))
    R2L = [("ESP_RX", "output", "input", 46, 86), ("ESP_TX2", "input", "output", 48, 88),
           ("ESP_RX2", "output", "input", 50, 90), ("ESP_TX", "input", "output", 52, 92)]
    # REQ-16 (HW-048): GPS nets reach the RS232 & Modules sheet (J4, J2/J3), ESP32 (assembled) and GNSS (assembled)
    G3 = [("GPS_TX", "input", "input", "output", 56, 94, 110, 216), ("GPS_RX", "output", "output", "input", 58, 96, 112, 219)]
    # R03 (HW-073, REQ-18): OLED sheet and the I2C_SDA / I2C_SCL ports removed
    extra.append(sheet_symbol(it, ITX, BY, 44, 42, root_uuid,
                              [(n, b, "L", y) for n, a, b, y in LINKS] +
                              [(n, a, "R", y) for n, a, b, y, y2 in R2L] + [(n, a, "R", y) for n, a, b, c, y, ye, yg, x in G3]))
    # R02 (HW-045) assembled options: ports to the existing RS232 & Modules nets (names kept there, no root label)
    extra.append(sheet_symbol(es, ITX, 82, 44, 18, root_uuid,
                              [(n, b, "R", y2) for n, a, b, y, y2 in R2L] +
                              [(n, b, "R", ye) for n, a, b, c, y, ye, yg, x in G3]))
    extra.append(sheet_symbol(gn, ITX, 106, 44, 12, root_uuid, [(n, c, "R", yg) for n, a, b, c, y, ye, yg, x in G3]))
    for (n, a, b, y, y2), x in zip(R2L, (207, 209, 211, 213)):
        s.wire((ITX + 44, y), (x, y), (x, y2), (ITX + 44, y2))
    for n, a, b, c, y, ye, yg, x in G3:
        s.wire((ITX + 44, y), (x, y), (x, yg), (ITX + 44, yg))
        s.wire((ITX + 44, ye), (x, ye))
    s.text("U3 ESP32-C3-MINI-1\nJ6 USB-C, U4 ESD\nSW1 RESET, SW2 BOOT", ITX + 1.5, 84, 1.27)
    s.text("U6 ATGM336H-5N\nJ7 antenna (u.FL)", ITX + 1.5, 108, 1.27)
    s.text("J1 radio connector (DA-15)\nJ5 RS232 port 2\nTP1-TP3 test pads", CNX + 1.5, BY + 2, 1.27)
    s.text("F1, D1, D2 input protection\nU1 buck 3.3 V\nU5 LDO 3.3 V (USB)\nD4 power LED", PWX + 1.5, BY + 2, 1.27)
    s.text("U2 RS232 transceiver\nJ4 GPS module socket\nJ2/J3 SuperMini sockets\nD5/D6 data LEDs", ITX + 1.5, BY + 2, 1.27)
    # signal links with the net name as a global label on a short stub (keeps the existing global net names)
    for n, a, b, y in LINKS:
        s.wire((CNX + 40, y), (ITX, y))
        s.wire((140, y), (140, y - 2))
        s.glabel(n, 140, y - 2, 0, "passive")
    # power flow arrows (graphics only)
    for x1, x2, name in ((CNX + 40, PWX, "VIN_RAW"), (PWX + 40, ITX, "+3V3")):
        y = 42 * U
        s.extra.append(mline([(x1 * U + 1, y), (x2 * U - 0.5, y)], dash=True))
        s.extra.append(mline([(x2 * U - 2.5, y - 1.2), (x2 * U - 0.5, y), (x2 * U - 2.5, y + 1.2)]))
        s.extra.append(mtext(name, (x1 + x2) / 2 * U, y - 1, 1.27, h="center", v="bottom"))
    s.text("INTERFACE NETS", 12, 85, 1.5, True)
    nets = [("RADIO_TX_232", "J1-7 (radio TX) -> U2"),
            ("RADIO_RX_232", "U2 -> J1-15 (radio RX)"),
            ("RS232_TX2", "U2 -> J5-1"),
            ("RS232_RX2", "J5-2 -> U2"),
            ("ESP_RX", "U2 -> ESP32 GPIO5 (from radio)"),
            ("ESP_TX", "ESP32 GPIO3 -> U2 (to radio)"),
            ("ESP_RX2", "U2 -> ESP32 GPIO7 (port 2)"),
            ("ESP_TX2", "ESP32 GPIO6 -> U2 (port 2)"),
            ("GPS_TX", "GPS -> ESP32 GPIO4"),
            ("GPS_RX", "ESP32 GPIO10 -> GPS")]
    s.text("\n".join(n for n, d in nets), 12, 88, 1.27)
    s.text("\n".join(d for n, d in nets), 27, 88, 1.27)
    s.text("POWER TREE", 84, 85, 1.5, True)
    s.text("Radio J1-2, 11-15 V -> F1 0.5 A -> D1 -> VIN\n"
           "VIN -> U1 buck, 2 A -> +3V3\n"
           "USB J6, 5 V -> D7 -> U5 LDO, 0.6 A -> +3V3\n"
           "+3V3 -> R25 -> +3V3_ESP (U3)\n"
           "+3V3 -> FB1 -> +3V3_GNSS (U6)\n"
           "+3V3 load: 0.43 A peak, 0.18 A average", 84, 88, 1.27)
    return extra
