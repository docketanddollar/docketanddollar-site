"""Common questions: /publications/<slug>/ pages that answer one question each from our own decisions.
Every figure is worked out at build time, so the pages stay in step with the data. Called from build.py after publications."""
import os, re, html as H, statistics, datetime
import seo_pages as S, seo_meta, publications as P
E = H.escape
PUBLISHED = "2026-12-27"   # day the pages first went live
QS = [("share-of-rate-increase-granted", "How much of a rate increase do utilities get?"),
      ("how-long-does-a-rate-case-take", "How long does a rate case take?"),
      ("rate-increase-monthly-bill", "How much does a rate increase add to a monthly bill?")]
NEW = "2026-12-29"   # day the pages in questions2.py go live

med = statistics.median
def _half(xs):
    a = statistics.quantiles(xs, n=4, method="inclusive"); return a[0], a[2]
def _pc(v): return f"{round(v)}%"
def _usd(v): return ("-" if v < 0 else "") + f"${abs(v):,.2f}"
def _mo(v): return f"{v:.1f}"
def _yr(r): return r["date"][:4]

def _bars(head, rows, top, note=""):
    """A table whose middle column is a bar. rows: (label, value, shown value, last cell[, css class])."""
    tr = "".join(f'<tr><th scope="row">{r[0]}</th><td class="qv">{r[2]}</td><td class="qb"><i class="{r[4] if len(r) > 4 else ""}" style="width:{max(0, r[1]) / top * 100:.1f}%"></i></td><td class="qn">{r[3]}</td></tr>' for r in rows)
    return (f'<table class="qt"><thead><tr><th>{head[0]}</th><th class="qv">{head[1]}</th><th class="qb" aria-hidden="true"></th><th class="qn">{head[2]}</th></tr></thead><tbody>{tr}</tbody></table>'
            + (f'<p class="qk">{note}</p>' if note else ""))

def _by(rows, key):
    d = {}
    for r in rows: d.setdefault(key(r), []).append(r)
    return d

def _press(rows):
    n = sum(1 for r in rows if r.get("src_type") == "press")
    return f"{n} of the {len(rows):,} decisions counted rest on a company filing, news report or similar source, not yet on the commission's own documents." if n else ""

def _state(root, ix, n): return f'<a href="{root}states/{S._slug(n)}/{ix}">{E(n)}</a>'

def q_share(dec, root, ix, updated):
    R = [r for r in dec if r.get("share") is not None]; v = [r["share"] for r in R]; n = len(v)
    lo, hi = _half(v); cur = updated[:4]
    none, under, most, full = (sum(1 for x in v if x <= 0), sum(1 for x in v if 0 < x < 50), sum(1 for x in v if 50 <= x < 100), sum(1 for x in v if x >= 100))
    y = _by(R, _yr); last = [r["share"] for r in y.get(cur, [])]
    asked, got = sum(r["req_rev"] for r in R), sum(r["appr_rev"] for r in R)
    size = [("Under $10 million", [r["share"] for r in R if r["req_rev"] < 10]), ("$10 million to $100 million", [r["share"] for r in R if 10 <= r["req_rev"] < 100]), ("$100 million or more", [r["share"] for r in R if r["req_rev"] >= 100])]
    lead = (f"<b>A typical US electric or gas utility is granted about {_pc(med(v))} of the increase it asks for.</b> "
            f"That is the median of {n:,} decisions since {min(y)}. {f'In {cur} so far it is {_pc(med(last))}, from {len(last)} decisions.' if len(last) >= 10 else ''}")
    ym = {k: med([r["share"] for r in x]) for k, x in y.items()}; low = min(ym, key=ym.get)
    st = sorted(((k, [r["share"] for r in x]) for k, x in _by(R, lambda r: r["_sn"]).items() if len(x) >= 15), key=lambda t: -med(t[1]))
    body = (f"<p>{lead}</p><p>The middle half of decisions fall between {_pc(lo)} and {_pc(hi)}. Added together, utilities asked for ${asked/1000:,.1f} billion a year in these cases and were granted ${got/1000:,.1f} billion, or {_pc(got/asked*100)}.</p>"
            "<h2>Full approval is rare</h2>"
            + _bars(("Share of the request granted", "Share of cases", "Decisions"), [(a, b / n * 100, _pc(b / n * 100), f"{b:,}") for a, b in (("All of it, or more", full), ("Half or more, but not all", most), ("Less than half", under), ("Nothing, or a rate cut", none))], 100 * max(full, most, under, none) / n)
            + "<h2>Year by year</h2>"
            + _bars(("Year", "Median granted", "Decisions"), [(f"{k}{' (so far)' if k == cur else ''}", ym[k], _pc(ym[k]), len(y[k])) for k in sorted(y, reverse=True)], 100)
            + (f'<p>The low point was 2018. The federal corporate tax rate <a href="https://www.puc.pa.gov/press-release/2018/puc-seeks-comments-on-corporate-federal-income-tax-rate-changes-and-the-effects-on-commission-regulated-public-utilities-ratepayers" rel="noopener">fell from 35% to 21%</a> on January 1 of that year, which lowered the costs many utilities could charge customers for.</p>' if low == "2018" else "")
            + f"<h2>{'Larger requests are cut more' if med(size[0][1]) > med(size[1][1]) > med(size[2][1]) else 'By size of request'}</h2>"
            + _bars(("Yearly increase asked for", "Median granted", "Decisions"), [(a, med(x), _pc(med(x)), len(x)) for a, x in size], 100)
            + f"<h2>By state</h2><p>States with at least 15 decisions that give both amounts. A low share does not prove a commission is strict: utilities there may simply ask for more.</p>"
            + _bars(("State", "Median granted", "Decisions"), [(_state(root, ix, k), med(x), _pc(med(x)), len(x)) for k, x in st], 100))
    how = f"We divide the yearly revenue increase granted by the increase asked for, in every decision where the source gives both. Multi-year plans count the first year. Rate steps for a single plant or project are left out. {_press(R)}"
    return dict(lead=lead, body=body, how=how, desc=f"US utilities are typically granted about {_pc(med(v))} of the rate increase they ask for, based on {n:,} electric and gas decisions. See the share by year, size and state.",
                seo="How much of a rate increase do utilities get?", blurb=f"About {_pc(med(v))} of what they ask for, based on {n:,} decisions. By year, size of request and state.",
                rel=[("tools/", "#calc", "Rate case planner: what would we get here?"), ("states/", "#scorecards", "State commission scorecards")])

def q_time(dec, root, ix, updated):
    R = [r for r in dec if r.get("months") and not {"Project step", "Formula rates and annual adjusters"} & set(r.get("tags") or [])]
    v = [r["months"] for r in R]; n = len(v); lo, hi = _half(v)
    e, g = ([r["months"] for r in R if r["service"] == s] for s in ("Electric", "Gas"))
    bk = [("Under 6 months", 0, 6), ("6 to 9 months", 6, 9), ("9 to 12 months", 9, 12), ("12 to 18 months", 12, 18), ("18 months or more", 18, 1e9)]
    bc = [(a, sum(1 for x in v if l <= x < h)) for a, l, h in bk]; yr1 = sum(1 for x in v if x < 12)
    se, li = ([r["months"] for r in R if r["outcome"] == o] for o in ("Settled", "Fully litigated"))
    st = sorted(((k, [r["months"] for r in x]) for k, x in _by(R, lambda r: r["_sn"]).items() if len(x) >= 10), key=lambda t: med(t[1]))
    same = abs(med(se) - med(li)) < 0.5
    lead = (f"<b>About {round(med(v))} months from filing to decision.</b> That is the median of {n:,} US electric and gas rate cases decided since {min(map(_yr, R))}. "
            f"The middle half took between {round(lo)} and {round(hi)} months, and {_pc(yr1 / n * 100)} were decided within a year.")
    body = (f"<p>{lead}</p><p>Electric cases ({_mo(med(e))} months) and gas cases ({_mo(med(g))} months) take about the same time.</p><h2>How long cases take</h2>"
            + _bars(("Filing to decision", "Share of cases", "Decisions"), [(a, b / n * 100, _pc(b / n * 100), f"{b:,}") for a, b in bc], 100 * max(b for _, b in bc) / n)
            + '<h2>Why it takes most of a year</h2><p>The commission\'s staff, consumer advocates and large customers go through the utility\'s costs, file their own recommendations and either settle or argue the case at hearings. Many states also set a time limit. '
              '<a href="https://psc.mo.gov/General/Ratemaking_Process" rel="noopener">Missouri</a> typically allows 11 months. '
              '<a href="https://mn.gov/puc/activities/financial-analysis/general-rate-case/" rel="noopener">Minnesota</a> generally allows 10, but the deadline can be extended.</p>'
            + ((f"<p>Settling does not make a case much shorter. " + (f"Settled cases and fully litigated ones both took a median of {_mo(med(se))} months.</p>" if _mo(med(se)) == _mo(med(li)) else f"Settled cases took a median of {_mo(med(se))} months and fully litigated ones {_mo(med(li))}.</p>")) if same else f"<p>Settled cases took a median {_mo(med(se))} months and fully litigated ones {_mo(med(li))}.</p>")
            + '<h2>Can rates go up before the decision?</h2><p>In some states, yes. Minnesota lets a utility collect interim rates while its case is open. If the final rates are lower, customers get a refund.</p>'
            + "<h2>By state, fastest first</h2><p>States with at least 10 cases where we know both dates.</p>"
            + _bars(("State", "Median months", "Decisions"), [(_state(root, ix, k), med(x), _mo(med(x)), len(x)) for k, x in st], max(med(x) for _, x in st)))
    how = f"We count from the day the utility filed to the day of the commission's decision, where we have both dates. If only the month of filing is known, we count from the middle of that month. Yearly formula rate updates and rate steps for a single plant are left out, because they follow a shorter process. {_press(R)}"
    return dict(lead=lead, body=body, how=how, desc=f"A US utility rate case typically takes about {round(med(v))} months from filing to decision, based on {n:,} electric and gas cases. See how long cases take in each state.",
                seo="How long does a rate case take?", blurb=f"About {round(med(v))} months from filing to decision, based on {n:,} cases. With the typical time in each state.",
                rel=[("calendar/", "", "Pending rate cases and expected decision dates"), ("states/", "#scorecards", "State commission scorecards")])

def q_bill(dec, root, ix, updated):
    R = [r for r in dec if r.get("bill") is not None and "Project step" not in (r.get("tags") or [])]
    cur = updated[:4]; y = _by(R, _yr); use = cur if min(sum(1 for r in y.get(cur, []) if r["service"] == s) for s in ("Electric", "Gas")) >= 10 else str(int(cur) - 1)
    f = lambda k, s: [r["bill"] for r in y.get(k, []) if r["service"] == s]
    e, g = f(use, "Electric"), f(use, "Gas"); el, eh = _half(e); gl, gh = _half(g)
    cuts = sum(1 for r in R if r["bill"] < 0)
    lead = (f"<b>In {use}{' so far' if use == cur else ''}, a typical rate case decision added about {_usd(med(e))} a month to a home electric bill and {_usd(med(g))} to a home gas bill.</b> "
            f"These are medians of {len(e)} electric and {len(g)} gas decisions whose source states the effect on a home.")
    rows = []
    for k in sorted(y, reverse=True):
        for s, c in (("Electric", ""), ("Gas", "g")):
            x = f(k, s)
            if x: rows.append((f"{k} {s.lower()}", med(x), _usd(med(x)), len(x), c))
    ex = sorted((r for r in R if r.get("src_type") != "press"), key=lambda r: (r["date"], abs(r.get("appr_rev") or 0)), reverse=True)[:10]
    tb = "".join(f'<tr><td><a href="{root}utilities/{r["ukey"]}/{ix}">{E(re.sub(r"\s*\(.*?\)", "", r["utility"]).strip())}</a><small>{E(r["_sn"])}, {E(r["service"].lower())}, {S._d(r["date"])}</small></td><td class="n"><b>{_usd(r["bill"])}</b></td><td>{E(r["bill_note"] or "typical home")}<small><a href="{E(r["url"])}" rel="noopener">Source</a></small></td></tr>' for r in ex)
    body = (f"<p>{lead}</p><p>The spread is wide. The middle half of {use} decisions added between {_usd(el)} and {_usd(eh)} a month for electricity, and between {_usd(gl)} and {_usd(gh)} for gas. Not every case raises bills: {cuts} of the {len(R)} decisions since {min(y)} lowered them.</p>"
            "<h2>Typical monthly change by year</h2>"
            + _bars(("Year and service", "Median a month", "Decisions"), rows, max(r[1] for r in rows))
            + "<h2>Recent examples</h2>"
            + f'<div class="scroll"><table class="ptab qx"><thead><tr><th>Utility and decision</th><th class="n">Change a month</th><th>For which home</th></tr></thead><tbody>{tb}</tbody></table></div>'
            + "<h2>Why your own bill may change by a different amount</h2><ul><li>The stated change assumes a set amount of electricity or gas. If you use more, you usually pay more of the increase.</li>"
              "<li>Many rate plans run for several years. The figures here are for the first year or step, and later ones can add more.</li>"
              "<li>A rate case mainly covers the cost of running the system. Fuel and power costs often change on a separate schedule.</li></ul>")
    how = f"We only use a monthly figure that the commission, the utility or another cited source states. We don't estimate one. {len(R)} of our {len(dec):,} decisions have such a figure, and the homes they describe use different amounts of energy, so treat the medians as a guide. Rate steps for a single plant or project are left out. {_press(R)}"
    return dict(lead=lead, body=body, how=how, desc=f"In {use}, a typical US rate case decision added about {_usd(med(e))} a month to a home electric bill and {_usd(med(g))} to a gas bill. See medians by year and recent examples.",
                seo="How much does a rate increase add to a monthly bill?", blurb=f"In {use}{' so far' if use == cur else ''}, about {_usd(med(e))} a month for electricity and {_usd(med(g))} for gas. By year, with recent examples.",
                rel=[("tools/", "#billcalc", "Bill impact calculator"), ("decisions/", "", "Every decision, with the stated bill change")])

CSS = (".seo .qt{width:100%;border-collapse:collapse;margin:0 0 18px}.seo .qt th,.seo .qt td{padding:7px 10px 7px 0;text-align:left;border-bottom:1px solid var(--line);vertical-align:middle}"
       ".seo .qt tbody th{font-weight:400;width:34%}.seo .qt .qv{text-align:right;white-space:nowrap;width:1%;padding-right:14px}.seo .qt td.qv{font-weight:700}.seo .qt .qn{text-align:right;white-space:nowrap;width:1%;color:var(--mute);padding-right:0}"
       ".seo .qt .qb i{display:block;height:14px;min-width:2px;background:var(--red);border-radius:0 4px 4px 0}.seo .qt .qb i.g{background:var(--gas)}.seo .qhow{color:var(--mute);font-size:14px}"
       ".seo .qx{min-width:0!important;width:100%}.seo .qx td,.seo .qx th{white-space:normal}"
       "@media(max-width:640px){.seo .qt{table-layout:fixed}.seo .qt th,.seo .qt td{font-size:14px;padding-right:8px;white-space:normal}.seo .qt thead th{font-size:12px;overflow-wrap:normal}.seo .qt tbody th{width:auto}.seo .qt th:first-child{width:33%}.seo .qt .qv{width:19%;padding-right:10px}.seo .qt .qb{width:30%}.seo .qt .qn{width:18%;padding-right:0}.seo .qx td,.seo .qx th{padding:9px 8px 9px 0;font-size:14px}}")

def build(html, docs, dec, cal, coms, make_nav, site, signup_url, ix, updated):
    sn = {c["code"]: c["state"] for c in coms}; dec = [{**r, "_sn": sn.get(r["state"], r["state"])} for r in dec]
    org = {"@type": "Organization", "name": "Docket & Dollar", "url": site, "logo": site + "assets/icon-192.png"}
    root = "../../"; urls = []; out_l = []
    import questions2 as Q2
    done = {s: fn(dec, root, ix, updated) for (s, _), fn in zip(QS, (q_share, q_time, q_bill))}
    done |= {s: fn(dec, root, ix, updated, cal, coms) for s, _, fn in Q2.QS}
    q2 = [(s, q) for s, q, _ in Q2.QS]; QA = q2[:1] + QS + q2[1:]
    d = datetime.date.fromisoformat(updated)
    for slug, q in QA:
        first_day = PUBLISHED if (slug, q) in QS else NEW
        x = done[slug]; url = f"{site}publications/{slug}/"
        others = "".join(f'<li><a href="{root}publications/{s}/{ix}">{E(t)}</a></li>' for s, t in QA if s != slug) + f'<li><a href="{root}allowed-roe/{ix}">What is the average allowed ROE?</a></li>'
        rel = "".join(f'<li><a href="{root}{p}{ix}{a}">{E(t)}</a></li>' for p, a, t in x["rel"])
        body = (f'<p class="crumb"><a href="{root}publications/{ix}">Publications</a></p><h1>{E(q)}</h1><p class="sub">US electric and gas utilities. Last updated {d:%B} {d.day}, {d.year}.</p>'
                f'<div class="pwrap"><article class="pbody">{x["body"]}<h2>How we worked this out</h2><p class="qhow">{x["how"]} <a href="{root}methodology/{ix}">How the data is built</a> · <a href="{root}downloads/us-rate-case-decisions.csv">Download every decision (CSV)</a></p>'
                f'<h2>Related</h2><ul class="prel">{rel}{others}</ul></article>'
                f'<aside class="paside"><h2>Free rate case alert</h2><p>Every new US rate case and decision, in a one-minute email each Monday. You can unsubscribe at any time.</p><p><a class="pbtn" href="{E(signup_url)}" rel="noopener">Sign up free</a></p></aside></div>')
        ld = seo_meta._ld(seo_meta._trail(site, ("Publications", site + "publications/"), (q, url)),
                          {"@type": "Article", "headline": q, "description": x["desc"], "url": url, "mainEntityOfPage": url, "datePublished": first_day, "dateModified": max(updated, first_day),
                           "author": org, "publisher": org, "isAccessibleForFree": True, "inLanguage": "en-US", "image": site + "assets/og-image.png"})
        t = S._shell(html, x["seo"] + " | Docket & Dollar", x["desc"], url, make_nav(root, "publications"), root + ix, body, signup_url, root, ix, ld=ld)
        t = t.replace("</style>\n</head>", P.CSS + CSS + "</style>\n</head>", 1).replace('<meta property="og:type" content="website">', '<meta property="og:type" content="article">')
        d_ = os.path.join(docs, "publications", slug); os.makedirs(d_, exist_ok=True)
        open(os.path.join(d_, "index.html"), "w", encoding="utf-8").write(t); urls.append(url)
    # the section on /publications/
    f_ = os.path.join(docs, "publications", "index.html"); t = open(f_, encoding="utf-8").read()
    import prerender; y, _a, _c = prerender.latest_roe(dec); ro = [r["appr_roe"] for r in dec if r.get("appr_roe") is not None and _yr(r) == y and r["service"] in ("Electric", "Gas")]
    li = "".join(f'<li><h3><a href="{s}/{ix}">{E(q)}</a></h3><p>{E(done[s]["blurb"])}</p></li>' for s, q in QA)
    li += f'<li><h3><a href="../allowed-roe/{ix}">What is the average allowed ROE?</a></h3><p>{f"{sum(ro)/len(ro):.2f}% in {y}{" so far" if _c else ""}, from {len(ro)} decisions. " if ro else ""}Electric and gas, year by year.</p></li>'
    mark = f'</ul><p><a href="{E(signup_url)}"'
    if t.count(mark) != 1: raise SystemExit("questions.py: the Publications page changed; check where the Common questions section goes")
    t = t.replace(mark, f'</ul><h2 id="questions">Common questions</h2><p class="sub">Short answers from our own data, updated as decisions come in.</p><ul class="plist qlist">{li}' + mark, 1)
    t = t.replace("</style>\n</head>", ".seo .qlist h3{margin:0 0 6px;font-size:19px}.seo .qlist li{padding:16px 0}.seo .qlist p{margin:0}</style>\n</head>", 1)
    open(f_, "w", encoding="utf-8").write(t)
    return urls, [(q, f"{site}publications/{s}/", done[s]["desc"]) for s, q in QA]
