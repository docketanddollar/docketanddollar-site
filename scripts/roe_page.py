"""/allowed-roe/: average allowed ROE by year, electric and gas each on their own. Called from build.py.
Every figure is worked out from our own decisions at build time."""
import datetime, html as H, os, re, statistics
import seo_meta, seo_pages as S, questions as Q
E = H.escape
med, mean = statistics.median, statistics.fmean
SVC = ("Electric", "Gas")
MIN = 10   # a year leads the page once both electric and gas have this many decisions

CSS = (".seo .figs{margin:0 0 20px}.seo .rfig svg{width:100%;height:auto;display:block}.seo .rfig{margin:14px 0 6px}.seo .rfig .pn{display:none}.seo .rfig text{fill:var(--mute);font:13px 'Instrument Sans',system-ui,sans-serif}"
       ".seo .rkey{display:flex;gap:18px;margin:0 0 4px;font-size:15px}.seo .rkey i{display:inline-block;width:18px;height:3px;vertical-align:middle;margin-right:7px;border-radius:2px}"
       ".seo .roet{width:100%;min-width:0}.seo .roet td,.seo .roet th{padding:9px 14px 9px 0}.seo .roet .n{text-align:right}.seo .roet td b{font-size:17px}.seo .roet td:first-child,.seo .roet td.n{white-space:nowrap}.seo .fn{margin-top:10px;color:var(--mute)}"
       ".seo details.rl{border-top:1px solid var(--line);padding:12px 0}.seo details.rl summary{cursor:pointer;font-weight:600}.seo details.rl table{margin-top:10px}"
       "@media(max-width:640px){.seo .rfig .pw{display:none}.seo .rfig .pn{display:block}.seo .roet td,.seo .roet th{padding:8px 8px 8px 0;font-size:14px}.seo .roet th{font-size:12px;white-space:normal}.seo .roet td b{font-size:15px}.seo .roet .o{display:none}.seo .roet td:first-child{white-space:normal}}")

def _chart(ys, val, w, h, step, cls):
    """Two lines, electric and gas. The table under it holds the same figures."""
    vs = [v for d in val.values() for v in d.values()]
    lo, hi = int(min(vs) * 10) / 10 - .1, int(max(vs) * 10) / 10 + .2
    L, R, T, B = 46, 16, 12, 28
    x = lambda y: L + (w - L - R) * (int(y) - int(ys[0])) / max(1, int(ys[-1]) - int(ys[0]))
    yy = lambda v: T + (h - T - B) * (hi - v) / (hi - lo)
    o = [f'<svg class="{cls}" viewBox="0 0 {w} {h}" role="img" aria-label="Average allowed ROE by year, electric and gas. The figures are in the tables below.">']
    t = lo
    while t <= hi + 1e-9:
        if abs(t / .2 - round(t / .2)) < 1e-6:
            o.append(f'<line x1="{L}" x2="{w - R}" y1="{yy(t):.1f}" y2="{yy(t):.1f}" stroke="var(--line)"/><text x="{L - 8}" y="{yy(t) + 4:.1f}" text-anchor="end">{t:.1f}%</text>')
        t = round(t + .1, 1)
    for y in ys:
        if (int(ys[-1]) - int(y)) % step == 0: o.append(f'<text x="{x(y):.1f}" y="{h - 6}" text-anchor="{"end" if y == ys[-1] else "middle"}">{y}</text>')
    for s, c in zip(reversed(SVC), ("var(--gas)", "var(--red)")):
        d = val[s]; pts = [(x(y), yy(d[y]), y) for y in ys if y in d]
        o.append(f'<polyline fill="none" stroke="{c}" stroke-width="2.5" stroke-linejoin="round" points="{" ".join(f"{a:.1f},{b:.1f}" for a, b, _ in pts)}"/>')
        o += [f'<circle cx="{a:.1f}" cy="{b:.1f}" r="4" fill="{c}" stroke="var(--bg)" stroke-width="2"><title>{s}, {y}: {d[y]:.2f}%</title></circle>' for a, b, y in pts]
    return "".join(o) + "</svg>"

def build(html, docs, dec, coms, make_nav, site, signup_url, ix, updated):
    root = "../"; p = S._p
    sn = {c["code"]: c["state"] for c in coms}
    rows = [{**r, "_sn": sn.get(r["state"], r["state"])} for r in dec if r.get("appr_roe") is not None and r["service"] in SVC]
    by = {s: {y: x for y, x in Q._by([r for r in rows if r["service"] == s], Q._yr).items()} for s in SVC}
    cur = updated[:4]; ys = sorted({Q._yr(r) for r in rows})
    f = max((y for y in ys if all(len(by[s].get(y, [])) >= MIN for s in SVC)))   # the year the page leads with
    so = " so far" if f == cur else ""
    roe = lambda xs: [r["appr_roe"] for r in xs]
    ask = lambda xs: [r["req_roe"] for r in xs if r.get("req_roe") is not None]
    avg = {s: {y: mean(roe(x)) for y, x in by[s].items()} for s in SVC}
    e, g = by["Electric"][f], by["Gas"][f]; both = e + g; ae, ag = avg["Electric"][f], avg["Gas"][f]
    prev = str(int(f) - 1)
    def move(s):
        a, b = round(avg[s][f], 2), round(avg[s].get(prev, avg[s][f]), 2); d = round(a - b, 2)
        return f"the same as in {prev}" if d == 0 else f"{abs(d):.2f} points {'higher' if d > 0 else 'lower'} than in {prev}"
    lead = (f"<b>In {f}{so}, the average allowed return on equity (ROE) is {ae:.2f}% for US electric utilities and {ag:.2f}% for gas utilities.</b> "
            f"That comes from {len(e)} electric and {len(g)} gas rate case decisions. The electric average is {move('Electric')}, and the gas average is {move('Gas')}.")
    if so == "": lead = lead.replace("the average allowed return on equity (ROE) is", "the average allowed return on equity (ROE) was").replace("The electric average is", "The electric average was").replace("the gas average is", "the gas average was")
    figs = "".join(f'<div><span class="big">{v:.2f}%</span><small>{t}</small></div>' for v, t in ((ae, f"electric, {f}{so}"), (ag, f"gas, {f}{so}"), (mean(roe(both)), f"both together, {len(both)} decisions")))
    shown = [y for y in ys if all(len(by[s].get(y, [])) >= MIN for s in SVC)]
    val = {s: {y: avg[s][y] for y in shown} for s in SVC}
    key = '<p class="rkey"><span><i style="background:var(--red)"></i>Electric</span><span><i style="background:var(--gas)"></i>Gas</span></p>'
    chart = key + f'<div class="rfig">{_chart(shown, val, 1040, 300, 1, "pw")}{_chart(shown, val, 360, 240, 2, "pn")}</div>'
    def table(s):
        tr = ""
        for y in reversed(ys):
            x = by[s].get(y)
            if not x: continue
            v, a = roe(x), ask(x)
            tr += (f'<tr><td>{y}{" (so far)" if y == cur else ""}</td><td class="n"><b>{mean(v):.2f}%</b></td><td class="n">{med(v) + 1e-9:.2f}%</td><td class="n">{f"{mean(a):.2f}%" if a else "–"}</td>'
                   f'<td class="n o">{min(v):.2f}% to {max(v):.2f}%</td><td class="n">{len(v)}</td></tr>')
        return ('<table class="roet"><thead><tr><th>Year</th><th class="n">Average allowed</th><th class="n">Median allowed</th><th class="n">Average asked</th><th class="n o">Lowest to highest</th><th class="n">Decisions</th></tr></thead>'
                f'<tbody>{tr}</tbody></table>')
    def ut(r): return f'<a href="{root}utilities/{r["ukey"]}/{ix}">{E(re.sub(r"\s*\(.*?\)", "", r["utility"]).strip())}</a>'
    def names(x, fn):
        k = fn(roe(x)); m = [r for r in x if r["appr_roe"] == k]; seen = {}
        for r in m: seen.setdefault(r["ukey"], f"{ut(r)} in {E(r['_sn'])}")
        l = list(seen.values()); l = l if len(l) < 4 else l[:3] + [f"{len(l) - 3} other" + ("s" if len(l) > 4 else "")]
        return f"{p(k)} ({l[0] if len(l) == 1 else ', '.join(l[:-1]) + ' and ' + l[-1]})"
    ends = {n: [r for r in both if r["outcome"] in o] for n, o in (("settled", ("Settled", "Partly settled")), ("litigated", ("Fully litigated",)))}
    det = "".join(f"<li><b>{s}:</b> the lowest was {names(x, min)} and the highest was {names(x, max)}. The middle half fell between {Q._half(roe(x))[0]:.2f}% and {Q._half(roe(x))[1]:.2f}%.</li>" for s, x in (("Electric", e), ("Gas", g)))
    if all(len(x) >= MIN for x in ends.values()):
        det += (f'<li><b>Settled or decided:</b> cases that settled in whole or in part averaged {mean(roe(ends["settled"])):.2f}% ({len(ends["settled"])} decisions). Cases the commission decided after a full hearing averaged {mean(roe(ends["litigated"])):.2f}% ({len(ends["litigated"])} decisions).</li>')
    gap = [r["req_roe"] - r["appr_roe"] for r in both if r.get("req_roe") is not None]
    det += f"<li><b>Asked and allowed:</b> utilities were allowed {mean(gap):.2f} points less than they asked for, on average, in the {len(gap)} decisions that state both.</li>"
    def lst(s, x):
        tr = "".join(f'<tr><td>{ut(r)}<small>{E(r["_sn"])}, {S._d(r["date"])}</small></td><td class="n">{p(r["req_roe"]) if r.get("req_roe") is not None else "–"}</td><td class="n"><b>{p(r["appr_roe"])}</b></td><td class="n"><a href="{E(r["url"])}" rel="noopener">{E((r.get("src_kind") or "Source").replace("commission ", "").capitalize())}</a></td></tr>'
                     for r in sorted(x, key=lambda r: (r["date"], r["utility"]), reverse=True))
        return f'<details class="rl"><summary>{s}: all {len(x)} decisions of {f}{so}</summary><table class="roet"><thead><tr><th>Utility</th><th class="n">Asked</th><th class="n">Allowed</th><th class="n">Source</th></tr></thead><tbody>{tr}</tbody></table></details>'
    d = datetime.date.fromisoformat(updated); press = sum(1 for r in rows if r.get("src_type") == "press")
    body = f"""<p class="crumb"><a href="{root}decisions/{ix}">Decisions</a></p>
<h1>Average allowed ROE for electric and gas utilities</h1>
<p class="sub">US rate case decisions, {ys[0]} to {ys[-1]}. Last updated {d:%B} {d.day}, {d.year}.</p>
<div class="figs">{figs}</div>
<p>{lead}</p>
<p>Allowed ROE is the profit rate a state commission lets a utility earn on the money its shareholders have invested. <a href="{root}publications/what-is-a-rate-case/{ix}">What a rate case decides</a></p>
<h2>Electric and gas, year by year</h2>
{chart}
<h2>Electric utilities: average allowed ROE by year</h2>
{table("Electric")}
<h2>Gas utilities: average allowed ROE by year</h2>
{table("Gas")}
<h2>A closer look at {f}</h2>
<ul>{det}</ul>
{lst("Electric", e)}{lst("Gas", g)}
<h2>How we worked this out</h2>
<p class="fn"><small>The average is the simple average of the return on equity allowed in each decision that sets one, by the year of the decision. Every decision counts once, whatever the size of the utility. Decisions that state no ROE, such as many "black box" settlements and city-owned or member-owned utilities, are left out. The average asked covers the decisions where the request is stated. Averages published elsewhere can differ, because each one counts a different set of cases. {press} of the {len(rows):,} decisions counted rest on a source other than the commission's own documents, such as a company filing or news report, and are labeled as such in the <a href="{root}decisions/{ix}">Decisions table</a>. Figures change as we add decisions. <a href="{root}methodology/{ix}">How the data is built</a> · <a href="{root}downloads/us-rate-case-decisions.csv">Download every decision (CSV)</a></small></p>
<h2>More on allowed returns</h2>
<ul><li><a href="{root}publications/highest-allowed-roe-by-state/{ix}">Which states allow the highest ROE</a></li>
<li><a href="{root}decisions/{ix}#roe">Allowed ROE by quarter, with the gap to the 10-year Treasury</a></li>
<li><a href="{root}states/{ix}#scorecards">Average allowed ROE by state, on a map</a></li>
<li><a href="{root}tools/{ix}#exhibit">Build a peer table of allowed ROEs</a></li></ul>"""
    title = f"Average allowed ROE {f}: electric and gas utilities | Docket & Dollar"
    desc = (f"Average allowed ROE in {f}{so}: {ae:.2f}% for electric utilities and {ag:.2f}% for gas utilities, from {len(both)} US rate case decisions. Year by year since {ys[0]}, with each source.")
    canon = site + "allowed-roe/"; org = {"@type": "Organization", "name": "Docket & Dollar", "url": site, "logo": site + "assets/icon-192.png"}
    ld = seo_meta._ld(seo_meta._trail(site, ("Decisions", site + "decisions/"), ("Average allowed ROE", canon)),
                      {"@type": "Dataset", "name": "Average allowed ROE by year, US electric and gas utilities", "description": desc, "url": canon,
                       "isAccessibleForFree": True, "license": site + "#data-terms", "creator": org, "publisher": org, "dateModified": updated,
                       "spatialCoverage": "United States", "temporalCoverage": f"{ys[0]}/{ys[-1]}",
                       "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": site + "downloads/us-rate-case-decisions.csv"}]})
    out = S._shell(html, title, desc, canon, make_nav(root, "decisions"), root + ix, body, signup_url, root, ix, ld=ld)
    out = out.replace("</style>\n</head>", CSS + "</style>\n</head>", 1)
    dd = os.path.join(docs, "allowed-roe"); os.makedirs(dd, exist_ok=True)
    open(os.path.join(dd, "index.html"), "w", encoding="utf-8").write(out)
    return [canon]
