"""Turns Chrome's RGB print PDF of card.html into the CMYK print file.

Usage: to-cmyk.py chrome.pdf business-card.pdf

Chrome (Skia) can only write DeviceRGB. This rewrites every colour operator in
the page content to a hand-picked DeviceCMYK value, drops the transparency keys
Chrome adds to its graphics states, adds trim and bleed boxes, and marks the
file as PDF/X-4 with a GRACoL 2006 output intent. Layout, text and fonts are
left exactly as Chrome wrote them.

An RGB colour that is not in CMYK below stops the build: add it to the table
on purpose rather than letting it through converted automatically.
"""
import hashlib
import re
import sys
import zlib
from datetime import datetime, timezone
from pathlib import Path

# Brand colours, sRGB hex -> C M Y K in percent. Picked against GRACoL 2006
# Coated 1 (delta E 2.5 or less from the sRGB colour), keeping ink count low.
CMYK = {
    "2f2f41": (60, 45, 0, 85),   # navy: K-led three-ink build, 190% total
    "e5261f": (0, 97, 100, 0),   # brand red
    "f88379": (0, 62, 46, 0),    # coral
    "5c5a5a": (0, 0, 0, 79),     # grey text: black ink only
    "000000": (0, 0, 0, 100),    # QR code: black ink only
    "ffffff": (0, 0, 0, 0),      # white: no ink (knockout)
}
MAX_INK = 300

PAGE_W, PAGE_H, BLEED = 270, 162, 9  # points; 0.125in bleed
ICC = Path("/usr/share/color/icc/colord/GRACoL_TR006_coated.icc")
ICC_NAME = "GRACoL2006_Coated1v2"
ICC_CONDITION = "CGATS TR 006"

COLOR_OP = re.compile(rb"(?<![\w.])([\d.]+) ([\d.]+) ([\d.]+) (rg|RG)(?![\w])")
FORBIDDEN = re.compile(rb"(?<![\w.])(?:rg|RG|g|G|sc|SC|scn|SCN|cs|CS|sh|Do|BI)(?![\w])")


def num(v):
    return ("%.4f" % (v / 100)).rstrip("0").rstrip(".") or "0"


def recolor(stream):
    used = set()

    def swap(m):
        rgb = "".join("%02x" % round(float(x) * 255) for x in m.groups()[:3])
        if rgb not in CMYK:
            sys.exit(f"to-cmyk: #{rgb} has no CMYK value; add it to the table")
        c = CMYK[rgb]
        used.add(c)
        op = b"k" if m.group(4) == b"rg" else b"K"
        return " ".join(num(v) for v in c).encode() + b" " + op

    out = COLOR_OP.sub(swap, stream)
    # Strip string operands before looking for operators that would bring in
    # another colour space, a shading or an image.
    bare = re.sub(rb"<[0-9A-Fa-f\s]*>|\((?:\\.|[^\\)])*\)", b"", out)
    left = FORBIDDEN.search(bare)
    if left:
        sys.exit(f"to-cmyk: unexpected operator {left.group().decode()!r} in page content")
    return out, used


def read_objects(data):
    """Returns {number: body bytes} from a PDF with a classic xref table."""
    start = int(re.search(rb"startxref\s+(\d+)\s+%%EOF\s*$", data).group(1))
    table = re.match(rb"xref\s+0 (\d+)\s+((?:\d{10} \d{5} [nf]\s+)+)trailer", data[start:])
    if not table:
        sys.exit("to-cmyk: expected a single classic xref table (Chrome's output)")
    objs = {}
    for n, row in enumerate(table.group(2).split(b"\n")):
        if not row.strip() or row.split()[2] != b"n":
            continue
        off = int(row.split()[0])
        head = re.match(rb"(\d+) 0 obj\s*", data[off:])
        assert head and int(head.group(1)) == n, f"bad xref entry {n}"
        body_start = off + head.end()
        stream = re.match(rb"<<.*?>>\s*stream\r?\n", data[body_start:], re.S)
        length = stream and re.search(rb"/Length (\d+)", stream.group(0))
        if stream and length and b"endobj" not in stream.group(0):
            end = body_start + stream.end() + int(length.group(1))
            end = data.index(b"endobj", end)
        else:
            end = data.index(b"endobj", body_start)
        objs[n] = data[body_start:end].rstrip()
    root = int(re.search(rb"/Root (\d+) 0 R", data[start:]).group(1))
    info = int(re.search(rb"/Info (\d+) 0 R", data[start:]).group(1))
    return objs, root, info


def split_stream(body):
    m = re.match(rb"(<<.*?>>)\s*stream\r?\n", body, re.S)
    length = int(re.search(rb"/Length (\d+)", m.group(1)).group(1))
    return m.group(1), body[m.end():m.end() + length]


def stream_obj(dic, payload):
    return dic + b"\nstream\n" + payload + b"\nendstream"


def xmp(title, created, doc_id):
    return f"""<?xpacket begin="﻿" id="W5M0MpCehiHzreSzNTczkc9d"?>
<x:xmpmeta xmlns:x="adobe:ns:meta/">
 <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
  <rdf:Description rdf:about=""
    xmlns:dc="http://purl.org/dc/elements/1.1/"
    xmlns:xmp="http://ns.adobe.com/xap/1.0/"
    xmlns:xmpMM="http://ns.adobe.com/xap/1.0/mm/"
    xmlns:pdf="http://ns.adobe.com/pdf/1.3/"
    xmlns:pdfxid="http://www.npes.org/pdfx/ns/id/">
   <dc:format>application/pdf</dc:format>
   <dc:title><rdf:Alt><rdf:li xml:lang="x-default">{title}</rdf:li></rdf:Alt></dc:title>
   <xmp:CreateDate>{created}</xmp:CreateDate>
   <xmp:ModifyDate>{created}</xmp:ModifyDate>
   <xmp:MetadataDate>{created}</xmp:MetadataDate>
   <xmp:CreatorTool>card.html, Chromium, to-cmyk.py</xmp:CreatorTool>
   <xmpMM:DocumentID>uuid:{doc_id}</xmpMM:DocumentID>
   <xmpMM:InstanceID>uuid:{doc_id}</xmpMM:InstanceID>
   <xmpMM:RenditionClass>default</xmpMM:RenditionClass>
   <xmpMM:VersionID>1</xmpMM:VersionID>
   <pdf:Producer>to-cmyk.py</pdf:Producer>
   <pdf:Trapped>False</pdf:Trapped>
   <pdfxid:GTS_PDFXVersion>PDF/X-4</pdfxid:GTS_PDFXVersion>
  </rdf:Description>
 </rdf:RDF>
</x:xmpmeta>
<?xpacket end="w"?>""".encode("utf-8")


def main(src, dst):
    for rgb, c in CMYK.items():
        assert sum(c) <= MAX_INK, f"#{rgb} is over {MAX_INK}% ink"
    objs, root, info = read_objects(Path(src).read_bytes())
    used = set()

    pages = [n for n, b in objs.items() if re.match(rb"<<\s*/Type /Page\b", b)]
    assert len(pages) == 2, f"expected 2 pages, found {len(pages)}"
    for n in pages:
        page = objs[n]
        assert b"/MediaBox [0 0 %d %d]" % (PAGE_W, PAGE_H) in page, "wrong page size"
        assert b"/XObject" not in page and b"/ColorSpace" not in page and b"/Shading" not in page \
            and b"/Pattern" not in page and b"/Group" not in page, "page has images, shadings or groups"
        boxes = b"/TrimBox [%d %d %d %d] /BleedBox [0 0 %d %d] " % (
            BLEED, BLEED, PAGE_W - BLEED, PAGE_H - BLEED, PAGE_W, PAGE_H)
        objs[n] = page.replace(b"/MediaBox", boxes + b"/MediaBox", 1)
        cn = int(re.search(rb"/Contents (\d+) 0 R", page).group(1))
        dic, raw = split_stream(objs[cn])
        new, u = recolor(zlib.decompress(raw))
        used |= u
        packed = zlib.compress(new, 9)
        objs[cn] = stream_obj(b"<</Filter /FlateDecode /Length %d>>" % len(packed), packed)
        # Graphics states: keep line settings, drop alpha and blend mode keys.
        for g in re.findall(rb"/G\d+ (\d+) 0 R", page):
            gs = re.sub(rb"/(?:ca|CA) [\d.]+\s*|/BM /\w+\s*|/SMask /\w+\s*", b"", objs[int(g)])
            assert not re.search(rb"/(ca|CA|BM|SMask|OP|op|OPM)\b", gs), "graphics state not cleaned"
            objs[int(g)] = gs if gs.strip(b"<> ") else b"<</Type /ExtGState>>"

    title = re.search(rb"/Title \((.*?)\)", objs[info]).group(1).decode()
    now = datetime.now(timezone.utc).replace(microsecond=0)
    stamp = now.strftime("D:%Y%m%d%H%M%S+00'00'").encode()
    objs[info] = (b"<</Title (%s) /Creator (card.html, Chromium) /Producer (to-cmyk.py) "
                  b"/CreationDate (%s) /ModDate (%s) /Trapped /False>>" % (title.encode(), stamp, stamp))

    nxt = max(objs) + 1
    icc_n, meta_n = nxt, nxt + 1
    icc = zlib.compress(ICC.read_bytes(), 9)
    objs[icc_n] = stream_obj(b"<</N 4 /Filter /FlateDecode /Length %d>>" % len(icc), icc)
    doc_id = hashlib.md5(b"".join(objs[n] for n in sorted(objs))).hexdigest()
    packet = xmp(title, now.isoformat(), doc_id)
    objs[meta_n] = stream_obj(b"<</Type /Metadata /Subtype /XML /Length %d>>" % len(packet), packet)
    intent = (b"/Metadata %d 0 R /OutputIntents [<</Type /OutputIntent /S /GTS_PDFX "
              b"/OutputConditionIdentifier (%s) /OutputCondition (GRACoL 2006 Coated 1) "
              b"/RegistryName (http://www.color.org) /Info (%s) /DestOutputProfile %d 0 R>>] " % (
                  meta_n, ICC_CONDITION.encode(), ICC_NAME.encode(), icc_n))
    objs[root] = objs[root].replace(b"/Pages", intent + b"/Pages", 1)

    out = bytearray(b"%PDF-1.6\n%\xd3\xeb\xe9\xe1\n")
    offsets = {}
    for n in sorted(objs):
        offsets[n] = len(out)
        out += b"%d 0 obj\n" % n + objs[n] + b"\nendobj\n"
    xref = len(out)
    size = max(objs) + 1
    out += b"xref\n0 %d\n0000000000 65535 f \n" % size
    for n in range(1, size):
        out += b"%010d 00000 n \n" % offsets[n] if n in offsets else b"0000000000 65535 f \n"
    out += (b"trailer\n<</Size %d /Root %d 0 R /Info %d 0 R /ID [<%s> <%s>]>>\nstartxref\n%d\n%%%%EOF\n"
            % (size, root, info, doc_id.encode(), doc_id.encode(), xref))
    Path(dst).write_bytes(out)
    print("CMYK values used:", ", ".join("/".join(map(str, c)) for c in sorted(used)))


if __name__ == "__main__":
    main(*sys.argv[1:3])
