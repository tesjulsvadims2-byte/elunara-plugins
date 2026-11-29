#!/usr/bin/env python3
"""Local pre-submission checks for a skills-only ChatGPT plugin.

Usage: python3 tools/validate_plugin.py plugins/<plugin>/source
Exit code 1 if any ERROR. Limits from knowledge-base/02-rules-and-limits.md (checked 2026-11-29).
"""
import json
import pathlib
import re
import struct
import sys

CATEGORIES = {"Productivity", "Creativity", "Developer Tools", "Business & Operations", "Data & Analytics",
              "Communication", "Education & Research", "Security", "Finance", "Healthcare", "Travel",
              "Entertainment", "Other"}
LISTING_FIELDS = ["displayName", "shortDescription", "longDescription", "developerName", "category",
                  "capabilities", "defaultPrompt", "brandColor", "websiteURL", "supportURL",
                  "privacyPolicyURL", "termsOfServiceURL", "logo", "composerIcon"]
# Sales wording that must not appear in listing text or skill files.
BANNED = [r"\$\s?\d", r"\bprices?\b", r"\bpricing\b", r"\bpaid\b", r"\bcheap", r"\d+\s?%\s?off", r"\bdiscount", r"\bfree trial", r"\bsale\b", r"\bpromo(tion|code)?\b",
          r"\bcoupon", r"\bcheckout\b", r"/start\b", r"\blimited time", r"\bonly today", r"\bact now",
          r"\bguarantee[sd]? (results|success|wealth)", r"\b4\.9\b", r"50,000\+", r"uncomfortably accurate"]
# Words allowed in skill files when they appear in a rule ("never quote a price").
SKILL_BANNED = [r"\$\s?\d", r"\d+\s?%\s?off", r"/start\b", r"\b4\.9\b", r"50,000\+"]

errors, warnings = [], []


def err(msg): errors.append(msg)
def warn(msg): warnings.append(msg)


def lum(hexc):
    c = [int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def check_image(root, rel, field):
    if not rel:
        err(f"{field}: missing"); return
    if not rel.startswith("./"):
        warn(f"{field}: docs show relative paths starting with './' (got {rel})")
    p = (root / rel).resolve()
    if not p.exists():
        err(f"{field}: file not found: {rel}"); return
    size = p.stat().st_size
    if size > 5 * 1024 * 1024:
        err(f"{field}: image over 5 MiB ({size} bytes)")
    ext = p.suffix.lower()
    if ext == ".png":
        w, h = struct.unpack(">II", p.read_bytes()[16:24])
    elif ext == ".svg":
        t = re.search(r"<svg\b[^>]*>", p.read_text()).group(0)
        vb = re.search(r'viewBox="\s*[\d.]+\s+[\d.]+\s+([\d.]+)\s+([\d.]+)"', t)
        wm, hm = re.search(r'\swidth="([\d.]+)"', t), re.search(r'\sheight="([\d.]+)"', t)
        if wm and hm:
            w, h = float(wm.group(1)), float(hm.group(1))
        elif vb:
            w, h = float(vb.group(1)), float(vb.group(2))
        else:
            err(f"{field}: SVG needs numeric width/height or viewBox"); return
        if re.search(r'(width|height)="[\d.]+(px|%|em|pt)"', t):
            err(f"{field}: SVG width/height must have no units")
    elif ext in (".jpg", ".jpeg", ".webp"):
        warn(f"{field}: dimensions not checked for {ext}"); return
    else:
        err(f"{field}: unsupported format {ext}"); return
    if w != h:
        err(f"{field}: image must be square ({w}x{h})")
    if not 48 <= w <= 4096:
        err(f"{field}: dimensions must be 48–4096 px ({w})")


def check_text(label, text, patterns):
    for pat in patterns:
        m = re.search(pat, text, re.I)
        if m:
            err(f"{label}: banned sales wording '{m.group(0)}' (pattern {pat})")


def main(root):
    root = pathlib.Path(root)
    pj = root / "plugin.json"
    if not pj.exists():
        err("plugin.json missing"); return
    m = json.loads(pj.read_text())
    name = m.get("name", "")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", name):
        err(f"name invalid: {name!r}")
    if not re.fullmatch(r"\d+\.\d+\.\d+([-+].+)?", m.get("version", "")):
        err("version must be semver")
    if not 0 < len(m.get("description", "")) <= 1024:
        err("description must be 1–1,024 chars")
    if len(m.get("author", {}).get("name", "")) > 120 or not m.get("author", {}).get("name"):
        err("author.name required, ≤120")
    if len(m.get("keywords", [])) > 25:
        err("keywords: max 25")
    if not m.get("homepage", "https://").startswith("https://"):
        err("homepage must be HTTPS")

    oa = m.get("extensions", {}).get("com.openai", {})
    i = oa.get("interface", {})
    limits = {"displayName": 30, "shortDescription": 30, "longDescription": 4000, "developerName": 80}
    for f, lim in limits.items():
        v = i.get(f, "")
        if not v:
            err(f"interface.{f}: required")
        elif len(v) > lim:
            err(f"interface.{f}: {len(v)} chars, limit {lim}")
    if i.get("category") not in CATEGORIES:
        err(f"interface.category: {i.get('category')!r} not one of the 13 categories")
    caps = i.get("capabilities", [])
    if len(caps) > 20 or any(len(c) > 120 or "\n" in c for c in caps):
        err("interface.capabilities: ≤20 entries, ≤120 chars, one line")
    prompts = i.get("defaultPrompt", [])
    if len(prompts) > 3:
        err("interface.defaultPrompt: max 3")
    if len({" ".join(p.split()).lower() for p in prompts}) != len(prompts):
        err("interface.defaultPrompt: duplicates")
    for p in prompts:
        if len(p) > 128 or "\n" in p:
            err(f"defaultPrompt too long or multi-line: {p!r}")
        if "@" in p:
            err(f"defaultPrompt contains @mention: {p!r}")
    for f in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        v = i.get(f)
        if not v:
            warn(f"interface.{f}: missing (required for MCP review; recommended)")
        elif not v.startswith("https://") or len(v) > 1024:
            err(f"interface.{f}: must be HTTPS ≤1,024")
        elif re.search(r"/start\b|checkout|cart", v):
            err(f"interface.{f}: must not point at a transactional page")
    bc = i.get("brandColor")
    if bc:
        if not re.fullmatch(r"#[0-9A-Fa-f]{6}", bc):
            err("brandColor must be #RRGGBB")
        elif contrast(bc, "#FFFFFF") < 2:
            err(f"brandColor contrast vs white {contrast(bc, '#FFFFFF'):.2f} < 2")
        elif not i.get("brandColorDark") and contrast(bc, "#212121") < 2:
            warn("brandColor contrast vs #212121 < 2; add brandColorDark")
    check_image(root, i.get("logo"), "logo")
    check_image(root, i.get("composerIcon"), "composerIcon")
    if oa.get("review", {}).get("commerce"):
        err("review.commerce is true: plugin commerce is physical goods only — Elunara plugins must not declare commerce")
    countries = oa.get("publication", {}).get("countries")
    if countries is not None and any(not re.fullmatch(r"[A-Z]{2}", c) for c in countries):
        err("publication.countries: uppercase 2-letter codes")

    listing_text = "\n".join([i.get("displayName", ""), i.get("shortDescription", ""), i.get("longDescription", ""),
                              m.get("description", ""), *prompts, oa.get("publication", {}).get("release_notes", "")])
    check_text("listing", listing_text, BANNED)

    cx = root / ".codex-plugin" / "plugin.json"
    if cx.exists():
        c = json.loads(cx.read_text())
        ci = c.get("interface", {})
        for f in LISTING_FIELDS:
            if ci.get(f) != i.get(f):
                err(f".codex-plugin interface.{f} differs from plugin.json")
        for f in ("name", "version", "description", "homepage", "keywords", "author"):
            if c.get(f) != m.get(f):
                err(f".codex-plugin {f} differs from plugin.json")
    else:
        warn(".codex-plugin/plugin.json missing (needed for Codex)")

    skills_dir = root / "skills"
    skill_names = set()
    for p in skills_dir.iterdir() if skills_dir.exists() else []:
        if p.is_file() or p.is_symlink():
            err(f"skills/{p.name}: files/symlinks directly under skills/ are ignored")
            continue
        if p.name.startswith("."):
            err(f"skills/{p.name}: must not start with '.'")
        sm = p / "SKILL.md"
        if not sm.exists():
            err(f"skills/{p.name}: no SKILL.md"); continue
        text = sm.read_text()
        fm = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if not fm:
            err(f"{sm}: missing YAML frontmatter"); continue
        sname = re.search(r"^name:\s*(.+)$", fm.group(1), re.M)
        sdesc = re.search(r"^description:\s*(.+)$", fm.group(1), re.M)
        if not sname or not sdesc:
            err(f"{sm}: frontmatter needs name and description"); continue
        sname = sname.group(1).strip()
        if sname in skill_names:
            err(f"duplicate skill name {sname}")
        skill_names.add(sname)
        if len(sdesc.group(1).strip()) > 1024:
            err(f"{sname}: description over 1,024 chars")
        if len(f"{name}:{sname}") > 64:
            err(f"{name}:{sname} over 64 chars")
        for f in p.rglob("*"):
            if f.is_file() and f.suffix in (".md", ".py", ".txt"):
                check_text(f"skills/{p.name}/{f.relative_to(p)}", f.read_text(), SKILL_BANNED)
                for url in re.findall(r"https?://[^\s)\"'>]+", f.read_text()):
                    if re.search(r"/start\b|checkout|/cart", url):
                        err(f"{f.name}: transactional link {url}")
                    if "elunarasanctuary.com" in url and "utm_source=chatgpt" not in url and "/samples/" not in url \
                            and url.rstrip("/").endswith("elunarasanctuary.com") is False:
                        warn(f"{f.name}: Elunara link without UTM tags: {url}")
        if re.search(r"\b(import (socket|urllib|requests|http)|from (urllib|requests|http))", "".join(
                f.read_text() for f in p.rglob("*.py"))):
            err(f"skills/{p.name}: script imports a network library")
    if not skill_names:
        err("no skills found")

    for f in root.rglob("*"):
        if f.name in ("hooks.json", ".app.json") or f.parts[-2:-1] == ("hooks",):
            err(f"{f}: hooks/app references can't be submitted")
        if len(f.relative_to(root).parts) > 20:
            err(f"{f}: path deeper than 20 segments")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"\n{len(errors)} error(s), {len(warnings)} warning(s)")
    sys.exit(1 if errors else 0)
