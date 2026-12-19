"""Save a free paper's full text for a pack, from official full-text services only.

    python -I _tools/fetch_paper.py OPENALEX_ID OUT_DIR        (e.g. W1878053330 library/x/works/a/p/sources/raw)

Order: Europe PMC full-text API (if the paper has a PMC id) > the PLOS journal's own PDF (DOI 10.1371)
> CORE, the aggregator of university archives (api.core.ac.uk). Without a key CORE gives no text and
rate-limits; with Seed's free key saved as a network secret (header Authorization: Bearer KEY) it returns the text.
University archives that answer programs with a "prove you're human" page are never worked around.
PDFs keep `Page N` lines (pdftotext); XML keeps `§ Section` headings, so cite `(key p 3)` or `(key § Discussion)`.
The file is named <first-author-surname>-<short-title>-<year>.md, so .gitignore keeps it private.
Prints the saved path, or `none:` with the reason. Exit 0 either way; exit 1 on bad input.
"""
import json, re, subprocess, sys, tempfile, time, xml.etree.ElementTree as ET
from pathlib import Path


def get(url, out=None):
    args = ["curl", "-sL", "--max-time", "90", "-w", "\n%{http_code} %{content_type}", url]
    if out:
        args[1:1] = ["-o", str(out)]
    r = subprocess.run(args, capture_output=True, text=not out)
    tail = (r.stdout if not out else r.stdout.decode()).rsplit("\n", 1)
    code, ctype = (tail[-1].split(" ", 1) + [""])[:2]
    return (tail[0] if not out else None), int(code or 0), ctype


def jats_text(xml):
    root = ET.fromstring(xml)
    out = []
    def walk(el, depth):
        tag = el.tag.split("}")[-1]
        if tag in ("ref-list", "fn-group", "table-wrap", "fig", "back", "front"):
            return
        if tag == "title":
            t = " ".join("".join(el.itertext()).split())
            if t:
                out.append(f"\n§ {t}\n")
            return
        if tag == "p":
            t = " ".join("".join(el.itertext()).split())
            if t:
                out.append(t + "\n")
            return
        for c in el:
            walk(c, depth + 1)
    for part in ("abstract", "body"):
        for el in root.iter():
            if el.tag.split("}")[-1] == part:
                out.append(f"\n§ {'Abstract' if part == 'abstract' else 'Body'}\n")
                walk(el, 0)
                break
    return "".join(out)


def pdf_text(pdf):
    pages = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True).stdout.split("\f")
    return "".join(f"\nPage {i}\n\n" + re.sub(r"[ \t]+", " ", p).strip() + "\n" for i, p in enumerate(pages, 1) if p.strip())


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 1
    wid, outdir = argv[1], Path(argv[2])
    w, code, _ = get(f"https://api.openalex.org/works/{wid}")
    if code != 200:
        print(f"none: OpenAlex {code}")
        return 1
    w = json.loads(w)
    ids, doi = w.get("ids", {}), (w.get("doi") or "").replace("https://doi.org/", "")
    first = (w["authorships"][0]["author"]["display_name"].split()[-1] if w["authorships"] else "anon").lower()
    short = "-".join(re.findall(r"[a-z0-9]+", (w.get("title") or "untitled").lower())[:5])
    name = f"{re.sub(r'[^a-z]', '', first)}-{short}-{w.get('publication_year')}.md"
    text, via = None, None
    pmcid = (ids.get("pmcid") or "").rstrip("/").split("/")[-1]
    if pmcid.isdigit():
        pmcid = "PMC" + pmcid
    if pmcid:
        x, code, _ = get(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML")
        if code == 200 and x.lstrip().startswith("<"):
            text, via = jats_text(x), f"Europe PMC full-text XML ({pmcid})"
    if not text and doi.startswith("10.1371/"):
        journal = {"pone": "plosone", "pbio": "plosbiology", "pmed": "plosmedicine", "pcbi": "ploscompbiol"}.get(doi.split(".")[2][:4], "plosone")
        tmp = Path(tempfile.mkdtemp()) / "p.pdf"
        _, code, ctype = get(f"https://journals.plos.org/{journal}/article/file?id={doi}&type=printable", tmp)
        if code == 200 and "pdf" in ctype:
            text, via = pdf_text(tmp), "PLOS journal PDF"
    if not text and doi:
        c, code, _ = get(f"https://api.core.ac.uk/v3/search/works/?q=doi:%22{doi}%22&limit=3")
        if code == 200:
            for hit in json.loads(c).get("results", []):
                ft = hit.get("fullText") or ""
                if len(ft) > 2000 and not ft.startswith("Not available"):
                    # with a free CORE key (saved as a network secret for api.core.ac.uk) the API returns the text itself
                    text, via = "\n§ Full text (CORE, no page numbers)\n" + ft, f"CORE API full text (work {hit.get('id')})"
                    break
                url = hit.get("downloadUrl") or ""
                if url:
                    tmp = Path(tempfile.mkdtemp()) / "c.pdf"
                    _, code2, ctype = get(url, tmp)
                    if code2 == 200 and "pdf" in ctype:
                        text, via = pdf_text(tmp), f"CORE ({url})"
                        break
        elif code == 429:
            print("none: CORE rate limit; wait and retry")
            return 0
    if not text or len(text) < 2000:
        print(f"none: no full text from Europe PMC, PLOS or CORE for {wid}")
        return 0
    lic = (w.get("best_oa_location") or {}).get("license") or "unknown"
    head = (f"# {w.get('title')}\n\nSource: https://doi.org/{doi}\nOpenAlex: {wid}\nPublished: {w.get('publication_year')}\n"
            f"Licence: {lic}\nText: {via}\nFetched: {time.strftime('%Y-%m-%d')}\n")
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / name).write_text(head + text, encoding="utf-8")
    print(f"saved {outdir / name} ({len(text.split())} words) via {via}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
