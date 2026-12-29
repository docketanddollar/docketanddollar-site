"""Extra sections on each utility page, all from data we already hold: how its latest decision compares with the state and
the country, notes on its recent decisions, and other recent decisions in the same state. Called from seo_pages.build."""
import html as H, re, statistics
import seo_pages as S
E = H.escape
SKIP_SHARE = {"Project step"}
SKIP_MONTHS = {"Project step", "Formula rates and annual adjusters"}
MIN_N = 3   # smallest group we show an average or median for

def _nm(r): return re.sub(r"\s*\(.*?\)", "", r["utility"]).strip()
def _back5(d): return f"{int(d[:4]) - 5}{d[4:]}"
def _val(r, k):
    tags = set(r.get("tags") or [])
    if k == "share" and tags & SKIP_SHARE or k == "months" and tags & SKIP_MONTHS: return None
    return r.get(k)

METRICS = [("appr_roe", "Allowed ROE", lambda v: f"{v:.2f}%", statistics.mean, "average"),
           ("share", "Share of the request granted", lambda v: "Rate cut" if v < 0 else f"{round(v)}%", statistics.median, "median"),
           ("appr_eq", "Equity share allowed", lambda v: f"{v:.1f}%", statistics.mean, "average"),
           ("months", "Months to decide", lambda v: f"{v:.1f}", statistics.median, "median")]

def compare(rows, dec):
    """Latest decision with a comparable figure, next to the same service in the state and the country over the five years before it."""
    r = next((r for r in rows if any(_val(r, k) is not None for k, *_ in METRICS)), None)
    if not r: return ""
    key, lo, hi = r["ukey"], _back5(r["date"]), r["date"]
    pool = [x for x in dec if x["ukey"] != key and x["service"] == r["service"] and lo < x["date"] <= hi]
    trs = []
    for k, label, fmt, fn, kind in METRICS:
        v = _val(r, k)
        if v is None: continue
        cells = []
        for grp in ([x for x in pool if x["state"] == r["state"]], pool):
            xs = [y for y in (_val(x, k) for x in grp) if y is not None]
            cells.append(f'<td class="n">{fmt(fn(xs))}<small>{kind} of {len(xs):,}</small></td>' if len(xs) >= MIN_N else '<td class="n">–</td>')
        if cells[1] == '<td class="n">–</td>': continue
        about = "about " if k == "months" and r.get("months_approx") else ""
        trs.append(f'<tr><th scope="row">{label}</th><td class="n"><b>{about}{fmt(v)}</b></td>{"".join(cells)}</tr>')
    if not trs: return ""
    sv = r["service"].lower(); st = E(r["_sn"])
    dash = " A dash means fewer than three decisions to compare with." if any("–</td>" in t for t in trs) else ""
    return (f'<h2>How it compares</h2><p>The {sv} decision of {S._d(r["date"])}, next to other utilities\' {sv} decisions in the five years up to that day.</p>'
            f'<div class="scroll"><table class="cmpt"><thead><tr><th>Figure</th><th class="n">This decision</th><th class="n">{st}</th><th class="n">US</th></tr></thead><tbody>{"".join(trs)}</tbody></table></div>'
            + (f'<p><small>{dash.strip()}</small></p>' if dash else ""))

def _facts(r):
    out = []
    if r.get("months") and re.match(r"^\d{4}-\d{2}-\d{2}$", r.get("filed") or ""): out.append(f'Filed {S._d(r["filed"])}, decided {r["months"]:.1f} months later')
    if r.get("appr_rb") is not None: out.append(f'Rate base allowed: {S._bm(r["appr_rb"])}' + (f' ({E(r["rb_basis"])})' if r.get("rb_basis") else ""))
    if r.get("appr_ror") is not None: out.append(f'Overall return allowed: {S._p(r["appr_ror"])}')
    if r.get("bill") is not None: out.append(f'Home bill: {"-" if r["bill"] < 0 else "+"}${abs(r["bill"]):,.2f} a month' + (f' ({E(r["bill_note"])})' if r.get("bill_note") else ""))
    if r.get("tags"): out.append("Topics: " + E(", ".join(r["tags"])))
    return out

def notes(rows, n=5):
    li = []
    for r in rows:
        f, t = _facts(r), (r.get("note") or "").strip()
        if not f and not t: continue
        li.append(f'<li><h3>{S._d(r["date"])}, {E(r["service"].lower())}{", " + E(r["_sn"]) if len({x["state"] for x in rows}) > 1 else ""}</h3>' + (f"<p>{E(t)}</p>" if t else "")
                  + (f'<p class="uf">{" · ".join(f)}</p>' if f else "") + "</li>")
        if len(li) == n: break
    if not li: return ""
    return f'<h2>{"About this decision" if len(rows) == 1 else "Notes on the latest decisions" if len(li) > 1 else "Notes"}</h2><ul class="unote">{"".join(li)}</ul>'

def others(rows, dec, coms, root, ix, n=5):
    r = rows[0]; key = r["ukey"]; st = r["_sn"]
    xs = sorted((x for x in dec if x["state"] == r["state"] and x["ukey"] != key), key=lambda x: x["date"], reverse=True)
    xs = sorted(xs[:n], key=lambda x: x["date"], reverse=True)
    c = next((c for c in coms if c["code"] == r["state"]), None)
    if not xs: return ""
    tr = "".join(f'<tr><td>{S._d(x["date"])}</td><td><a href="{root}utilities/{x["ukey"]}/{ix}">{E(_nm(x))}</a><small>{E(x["service"])}</small></td><td class="n">{S._bm(x["appr_rev"])}</td><td class="n">{S._p(x["appr_roe"])}</td></tr>' for x in xs)
    where = ("the " if st == "District of Columbia" else "") + E(st)
    return (f'<h2>Other recent decisions in {where}</h2><div class="scroll"><table class="cmpt cmpd"><thead><tr><th>Date</th><th>Utility</th><th class="n">Granted a year</th><th class="n">Allowed ROE</th></tr></thead><tbody>{tr}</tbody></table></div>'
            f'<p class="cmpa"><a href="{root}states/{S._slug(st)}/{ix}">All {E(st)} decisions{" and the members of the " + E(c["name"]) if c else ""}</a></p>')

CSS = (".seo .cmpt{min-width:0!important;width:100%}.seo .cmpt th,.seo .cmpt td{white-space:normal}.seo .cmpt tbody th{font-weight:400;text-align:left;border-bottom:1px solid var(--line)}.seo .cmpd td:first-child{white-space:nowrap}.seo .cmpa{margin-top:14px}"
       ".seo .unote{list-style:none;margin:0;padding:0}.seo .unote li{padding:14px 0;border-bottom:1px solid var(--line)}.seo .unote h3{margin:0 0 4px;font-size:18px}.seo .unote p{margin:0}.seo .unote .uf{color:var(--mute);font-size:14px;margin-top:6px}"
       "@media(max-width:640px){.seo .cmpt th,.seo .cmpt td{padding:9px 8px 9px 0;font-size:14px}}")
