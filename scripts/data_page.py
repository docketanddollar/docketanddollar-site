"""/rate-case-data/: one page for the free downloads. Says what each file holds, how complete it is, where the
figures come from and how the data may be used. Every number is worked out at build time. Called from build.py."""
import os, html as H, datetime
import seo_pages as S, seo_meta
E = H.escape
SLUG = "rate-case-data"
PUBLISHED = "2026-12-29"   # day the page first went live
FILES = ("docket-and-dollar-database.xlsx", "us-rate-case-decisions.csv", "us-pending-rate-cases.csv", "us-utility-commissioners.csv")

# Every column of us-rate-case-decisions.csv, in order. The build stops if the file and this list differ.
COLUMNS = [
    ("date", "Day of the commission's decision"), ("state", "State, as a two-letter code (DC included)"), ("utility", "Utility"), ("holding", "Parent company"),
    ("service", "Electric or Gas"), ("docket", "Docket or case number; n/s means not stated"),
    ("req_rev", "Yearly revenue change asked for, $ millions"), ("appr_rev", "Yearly revenue change granted, $ millions; negative is a rate cut"),
    ("share", "Granted as a percentage of asked"), ("req_roe", "Return on equity asked for, %"), ("appr_roe", "Return on equity allowed, %"),
    ("req_eq", "Common equity share asked for, %"), ("appr_eq", "Common equity share allowed, %"),
    ("bill", "Monthly change on a typical home bill, $, where the source states it"), ("bill_note", "The usage or home that bill change assumes"),
    ("filed", "Date the case was filed; some give only the month"), ("months_to_decision", "Months from filing to decision"),
    ("req_rb", "Rate base asked for, $ millions"), ("appr_rb", "Rate base allowed, $ millions"), ("rb_basis", "How that rate base is measured"),
    ("req_ror", "Overall rate of return asked for, %"), ("appr_ror", "Overall rate of return allowed, %"),
    ("req_cod", "Cost of debt asked for, %"), ("appr_cod", "Cost of debt allowed, %"), ("eq_basis", "How the equity share is measured"),
    ("roe_why", "What decided the ROE, in our words"), ("outcome", "Settled, partly settled, fully litigated or not stated"), ("topics", "Topics the case dealt with"),
    ("note", "Notes, such as later steps of a multi-year plan"), ("src_type", "order or release for a commission or city document; press for any other source"),
    ("src_kind", "Kind of source, such as commission order or company filing"), ("src", "Name of the source"), ("url", "Link to the source"),
    ("field_sources", "Sources of single figures that come from another document"),
]

def _size(p):
    n = os.path.getsize(p); return f"{n / 1e6:.1f} MB" if n >= 1e6 else f"{round(n / 1e3)} KB"

def build(html, docs, dec, cal, coms, cols, make_nav, site, signup_url, ix, updated):
    if [c for c, _ in COLUMNS] != list(cols):
        raise SystemExit("data_page.py: the decisions CSV has different columns now; update COLUMNS")
    root, url = "../", f"{site}{SLUG}/"
    n, first = len(dec), min(r["date"] for r in dec)[:4]
    d = datetime.date.fromisoformat(updated); day = f"{d:%B} {d.day}, {d.year}"
    states = len({r["state"] for r in dec} - {"DC"}); where = ("all 50 states" if states == 50 else f"{states} states") + (" and DC" if any(r["state"] == "DC" for r in dec) else "")
    kind = {k: sum(1 for r in dec if r.get("src_type") == k) for k in ("order", "release", "press")}
    if sum(kind.values()) != n: raise SystemExit("data_page.py: a decision has an unknown src_type")
    seats = sum(1 for c in coms for p in c["people"])
    has = lambda k: sum(1 for r in dec if r.get(k) not in (None, "", "Not stated"))
    size = {f: _size(os.path.join(docs, "downloads", f)) for f in FILES}
    dl = lambda f, t, c="": f'<a class="{c}" href="{root}downloads/{f}" download>{t}</a>'

    cards = "".join(f'<li><h3>{t}</h3><p>{x}</p><p class="fdl">{dl(f, b, "xl")}<small>{size[f]}</small></p></li>' for f, t, x, b in (
        (FILES[0], "Full database", f"Everything in one workbook, with a sheet each for decisions, pending cases and commissioners, plus the ROEs that staff and other parties recommended in some cases.", "Download Excel"),
        (FILES[1], "Decisions", f"{n:,} electric and gas decisions since {first}, one per row: revenue and ROE asked and allowed, equity share, outcome and source.", "Download CSV"),
        (FILES[2], "Pending cases", f"{len(cal)} open cases: what the utility asks for, the expected decision date and our estimate of the allowed ROE.", "Download CSV"),
        (FILES[3], "Commissioners", f"{seats} commission seats in all 50 states and DC: who holds each one, how they were chosen and when the term ends.", "Download CSV")))
    cov = [("Outcome", "outcome"), ("Revenue granted", "appr_rev"), ("Revenue asked for", "req_rev"), ("ROE allowed", "appr_roe"), ("Equity share allowed", "appr_eq"),
           ("ROE asked for", "req_roe"), ("Overall return allowed", "appr_ror"), ("Home bill change", "bill"), ("Rate base allowed", "appr_rb")]
    cov = sorted(((a, has(k)) for a, k in cov), key=lambda t: -t[1])
    bars = "".join(f'<tr><th scope="row">{a}</th><td class="qv">{round(c / n * 100)}%</td><td class="qb"><i style="width:{c / n * 100:.1f}%"></i></td><td class="qn">{c:,}</td></tr>' for a, c in cov)
    yrs = {}
    for r in dec: yrs.setdefault(r["date"][:4], []).append(r["service"])
    yr = "".join(f'<tr><td>{y}{" (so far)" if y == updated[:4] else ""}</td><td class="n">{yrs[y].count("Electric")}</td><td class="n">{yrs[y].count("Gas")}</td><td class="n"><b>{len(yrs[y])}</b></td></tr>' for y in sorted(yrs, reverse=True))
    colrows = "".join(f"<tr><td><code>{c}</code></td><td>{E(t)}</td></tr>" for c, t in COLUMNS)
    body = f"""<h1>Free utility rate case data</h1>
<p class="sub">Download the whole Docket &amp; Dollar database. No account needed. Last updated {day}.</p>
<p>These files cover {n:,} US electric and gas utility rate case decisions from {first} to today, in {where}. They show what each utility asked for, what the commission allowed, and a link to the source of each row. You can also get {len(cal)} pending cases and the commissioners who decide them.</p>
<ul class="fcs">{cards}</ul>
<h2>Where the figures come from</h2>
<p>{kind["order"]:,} decisions rest on a decision document of the commission, or of the city that sets the rates. Another {kind["release"]:,} rest on a commission release or report. The other {kind["press"]:,} rest on a company filing, news report or similar source, and are not yet confirmed against the order. In the CSV they have <code>press</code> in the <code>src_type</code> column, so you can filter them out. <a href="{root}methodology/{ix}">How we build and check the data</a></p>
<h2>What the decisions cover</h2>
<p>Many orders and settlements leave a figure out, and we leave it blank rather than estimate it. This is how many of the {n:,} decisions have each one.</p>
<table class="qt"><thead><tr><th>Figure</th><th class="qv">Share</th><th class="qb" aria-hidden="true"></th><th class="qn">Decisions</th></tr></thead><tbody>{bars}</tbody></table>
<h2>Decisions by year</h2>
<p>We don't have every US decision. Some orders are not online or could not be read, and we add older ones as we find them.</p>
<table class="yrt"><thead><tr><th>Year</th><th class="n">Electric</th><th class="n">Gas</th><th class="n">All</th></tr></thead><tbody>{yr}</tbody></table>
<h2 id="terms">Using the data</h2>
<p>The data is free to use and quote with credit and a link to Docket &amp; Dollar. Please ask us before republishing the database, or a large part of it, or using it in a paid product. You can cite it like this:</p>
<p class="cite">Docket &amp; Dollar, US utility rate case database, updated {day}, {url}</p>
<h2>Every column in the decisions CSV</h2>
<details class="cold"><summary>Show all {len(COLUMNS)} columns</summary><table class="ct"><thead><tr><th>Column</th><th>What it holds</th></tr></thead><tbody>{colrows}</tbody></table></details>
<h2>Rather look something up?</h2>
<ul><li><a href="{root}decisions/{ix}">Search and filter the decisions</a></li><li><a href="{root}calendar/{ix}">Pending cases and expected decision dates</a></li><li><a href="{root}allowed-roe/{ix}">Average allowed ROE by year</a></li><li><a href="{root}states/{ix}">State commission scorecards</a></li></ul>"""
    title = "Free utility rate case data: download CSV and Excel | Docket & Dollar"
    desc = f"Download free US utility rate case data in CSV or Excel: {n:,} electric and gas decisions since {first}, with revenue and ROE asked and allowed, and sources."
    org = {"@type": "Organization", "name": "Docket & Dollar", "url": site, "logo": site + "assets/icon-192.png"}
    dist = [{"@type": "DataDownload", "name": f, "encodingFormat": "text/csv" if f.endswith("csv") else "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", "contentUrl": site + "downloads/" + f} for f in FILES]
    ld = seo_meta._ld(seo_meta._trail(site, ("Free utility rate case data", url)),
                      {"@type": "Dataset", "@id": url + "#dataset", "name": "Docket & Dollar US rate case database", "alternateName": "Free US utility rate case data", "url": url,
                       "description": f"{n:,} US electric and gas utility rate case decisions since {first}, with revenue asked and granted, return on equity (ROE) asked and allowed, equity ratios, outcomes and the source of each row, plus {len(cal)} pending cases and the state utility commissioners. {kind['press']:,} decisions rest on a source other than the commission's own documents and are marked.",
                       "isAccessibleForFree": True, "license": site + "#data-terms", "creator": org, "publisher": org, "datePublished": PUBLISHED, "dateModified": max(updated, PUBLISHED),
                       "spatialCoverage": "United States", "temporalCoverage": f"{first}/{updated}", "keywords": ["utility rate case data", "rate case", "allowed ROE", "return on equity", "utility regulation", "public utility commission"],
                       "variableMeasured": ["Revenue increase asked for", "Revenue increase granted", "ROE asked for", "ROE allowed", "Equity ratio", "Rate base", "Home bill change", "Outcome"], "distribution": dist})
    css = (".seo .fcs{list-style:none;margin:26px 0 0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}.seo .fcs li{border:1px solid var(--line);border-top:4px solid var(--red);padding:16px 18px 18px;display:flex;flex-direction:column}"
           ".seo .fcs h3{margin:0 0 6px;font-size:20px}.seo .fcs p{margin:0;font-size:15px}.seo .fcs .fdl{margin-top:auto;padding-top:16px;display:flex;flex-wrap:wrap;align-items:center;gap:6px 12px}.seo .fcs small{color:var(--mute)}"
           ".seo .yrt{border-collapse:collapse;width:100%;min-width:0!important}.seo .yrt td,.seo .yrt th{padding:7px 10px 7px 0;border-bottom:1px solid var(--line)}"
           ".seo .cite{border-left:4px solid var(--red);padding:4px 0 4px 14px;overflow-wrap:anywhere}.seo .cold summary{cursor:pointer;font-weight:600;padding:6px 0}.seo .ct{border-collapse:collapse;width:100%;min-width:0!important}.seo .ct td,.seo .ct th{padding:7px 14px 7px 0;text-align:left;white-space:normal;border-bottom:1px solid var(--line)}.seo .ct td:first-child{white-space:nowrap;width:1%}"
           "@media(max-width:1000px){.seo .fcs{grid-template-columns:1fr 1fr}}@media(max-width:600px){.seo .fcs{grid-template-columns:1fr}.seo .ct code{font-size:12px}}")
    import questions
    out = S._shell(html, title, desc, url, make_nav(root, "decisions"), root + ix, body, signup_url, root, ix, ld=ld)
    out = out.replace("</style>\n</head>", questions.CSS + css + "</style>\n</head>", 1)
    d_ = os.path.join(docs, SLUG); os.makedirs(d_, exist_ok=True)
    open(os.path.join(d_, "index.html"), "w", encoding="utf-8").write(out)
    return [url]
