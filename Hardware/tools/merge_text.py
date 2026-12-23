"""HW-099: text-only merge of a generated schematic into Hardware/*.kicad_sch.

A plain build.py run into Hardware/ renumbers #PWR symbols and gives wires / labels new UUIDs. For a text change use:
    1. edit the texts in build.py / docsheets.py (long notes go to docs/Schematic-Notes.md)
    2. python build.py <temp dir>                       (never build into Hardware/ for a text change)
    3. python merge_text.py <temp dir> <Hardware dir>
Only free texts, polylines and rectangles are replaced, plus the position / scale of existing images. Every other
byte (symbols, wires, labels, junctions, sheet pins, UUIDs, image data) stays as it is; unchanged texts keep their
UUID, so a second run changes nothing. Symbol, wire or net changes are NOT merged; they are reported as a warning.
"""
import collections, os, re, sys
from sexp import parse, find1, dump

DOC = ("text", "polyline", "rectangle")
TOK = re.compile(r'"(?:[^"\\]|\\.)*"|[()]')


def split(txt):
    """[(kind, chunk)] of the file; kind = name of a top-level child, None for the bytes in between."""
    out, depth, pos, start = [], 0, 0, 0
    for m in TOK.finditer(txt):
        if m.group(0) == "(":
            depth += 1
            if depth == 2:
                start = m.start()
        elif m.group(0) == ")":
            if depth == 2:
                out += [(None, txt[pos:start]), (re.match(r"\((\w+)", txt[start:]).group(1), txt[start:m.end()])]
                pos = m.end()
            depth -= 1
    return out + [(None, txt[pos:])]


def key(tree):
    """Hashable content without UUIDs."""
    return tuple(key(e) if isinstance(e, list) else e for e in tree if not (isinstance(e, list) and e[:1] == ["uuid"]))


def merge(old, new):
    parts, gen = split(old), [(k, parse(c)) for k, c in split(new) if k]
    want = [(key(t), t) for k, t in gen if k in DOC]
    left = collections.Counter(k for k, t in want)
    images = [t for k, t in gen if k == "image"]
    assert len(images) == sum(k == "image" for k, c in parts), "image count differs"
    out, last, ins = [], None, None          # ins = index in out where the new texts go
    for k, c in parts:
        if k in DOC:
            kk = key(parse(c))
            if left[kk] > 0:
                left[kk] -= 1
                out.append(c)
            else:
                out.pop()                    # drop the object with the white space before it
            ins = len(out)
        elif k == "image":
            img, tree = images.pop(0), parse(c)
            for f in ("at", "scale"):
                a, b = dump(find1(tree, f)), dump(find1(img, f))
                assert c.count(a) == 1
                c = c.replace(a, b)
            out.append(c)
        else:
            out.append(c)
            if k in ("lib_symbols",) and ins is None:
                ins = len(out)
    add = []
    for k, t in want:
        if left[k] > 0:
            left[k] -= 1
            add += ["\n\t" + dump(t, 1)]
    out[ins:ins] = add
    rest = lambda ps: collections.Counter(key(parse(c)) for k, c in ps if k and k not in DOC + ("image",))
    a, b = rest(parts), rest(split(new))
    return "".join(out), len(add), sum((a - b).values()) + sum((b - a).values())


if __name__ == "__main__":
    src, dst = sys.argv[1:3]
    for fn in sorted(f for f in os.listdir(dst) if f.endswith(".kicad_sch")):
        old, new = (open(os.path.join(d, fn), encoding="utf8", newline="").read() for d in (dst, src))
        txt, n, diff = merge(old, new)
        fixed = lambda t: [c for k, c in split(t) if k and k not in DOC + ("image",)]
        assert fixed(old) == fixed(txt), fn + ": non-text object changed"
        if txt != old:
            with open(os.path.join(dst, fn), "w", encoding="utf8", newline="") as fh:
                fh.write(txt)
        print("%-24s %3d new text/graphic objects%s" % (fn, n, "" if not diff else
              "   WARNING: %d other objects differ from the generated file (not merged)" % diff))
