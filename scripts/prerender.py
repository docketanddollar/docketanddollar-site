"""Fill the main pages' headline numbers and tables in the static HTML, so readers and crawlers
that do not run JavaScript see the data. The page scripts replace the same elements on load
with identical content, so people with JavaScript see no change."""
import re, statistics, datetime, html as H

E = H.escape
def _r(x): return int(x + 0.5) if x >= 0 else -int(-x + 0.5)      # Math.round
def _fd(s):
    if not s: return "Not set"
    p = s.split("-")
    d = datetime.date(int(p[0]), int(p[1]), int(p[2]) if len(p) > 2 else 1)
    return f"{d:%b} {d.day}, {d.year}" if len(p) > 2 else f"{d:%b} {d.year}"
def _fx(v, n=1): return f"{v:,.{n}f}"
def _strip0(s): return s[:-2] if s.endswith(".0") else s
def M(v):
    a = abs(v); s = "-$" if v < 0 else "$"
    if a >= 1000: t = f"{a/1000:.2f}"; t = t[:-1] if t.endswith("0") else t; return s + t + "bn"
    if a >= 100: return s + str(_r(a)) + "M"
    return s + _strip0(f"{a:.1f}") + "M"
def _states(dec):
    n = {r["state"] for r in dec}
    return f"{len(n) - 1} states and DC" if "DC" in n else f"{len(n)} states"

def _set(out, el_id, inner, tag=None):
    """Replace the inner HTML of the element with this id (first match, element must be empty or hold a placeholder)."""
    m = re.search(r'(<(\w+)[^>]*\bid="' + re.escape(el_id) + r'"[^>]*>)(.*?)(</\2>)', out, re.S)
    assert m, ("prerender: element not found", el_id)
    return out[:m.start(3)] + inner + out[m.end(3):]

def latest_roe(dec):
    """Newest year with at least 10 decisions that set an ROE: (year, average, is it the current year)."""
    from settings import UPDATED
    by = {}
    for r in dec:
        if r.get("appr_roe") is not None and r["service"] in ("Electric", "Gas"): by.setdefault(r["date"][:4], []).append(r["appr_roe"])
    y = max(k for k, v in by.items() if len(v) >= 10)
    return y, sum(by[y]) / len(by[y]), y == UPDATED[:4]

def home(out, dec, cal, root):
    sh = [r["share"] for r in dec if r.get("share") is not None]
    ro = [r["appr_roe"] for r in dec if r.get("appr_roe") is not None]
    out = _set(out, "k1", f"{_r(statistics.median(sh))}%")
    out = _set(out, "k1s", f"median share of the ask granted ({len(sh)} decisions)")
    out = _set(out, "k2", f"{sum(ro) / len(ro):.2f}%")
    out = _set(out, "k3", str(len(dec)))
    out = _set(out, "k3s", "decisions in " + _states(dec))
    out = _set(out, "k4", str(len(cal)))
    first = min(r["date"] for r in dec)[:4]
    yr, avg, cur = latest_roe(dec)
    out = _set(out, "hline", f"See what utilities asked for, and what they got: <b>{len(dec):,} electric and gas decisions</b> since {first} and <b>{len(cal)} pending cases</b>, in {_states(dec)}. "
               f"The average allowed ROE in {yr}{' so far' if cur else ''} is <b>{avg:.2f}%</b>. Each figure links to its source.")
    out = _set(out, "k2s", f"average allowed ROE, {first} to {max(r['date'] for r in dec)[:4]} ({avg:.2f}% in {yr}{' so far' if cur else ''})")
    nx = sorted([c for c in cal if c.get("due")], key=lambda c: c["due"])[:5]
    out = _set(out, "hnext", "".join(
        f'<li><b><a href="{root}calendar/">{E(c["utility"])}</a></b><small>{E(c["state"])} · {E(c["service"])} · decision expected {_fd(c["due"])}'
        + (f' · asks ${_strip0(f"{float(c["req_rev"]):.1f}")}M' if c.get("req_rev") is not None else "") + "</small></li>" for c in nx))
    rows = sorted([r for r in dec if r.get("req_rev") is not None and r.get("appr_rev") is not None and r["req_rev"] > 0 and r.get("src_type") != "press"],
                  key=lambda r: r["date"], reverse=True)[:6]
    av = []
    for r in rows:
        s = r["appr_rev"] / r["req_rev"] * 100; w = max(0, min(100, s))
        roe = (f'<span class="ar-roe">ROE {r["appr_roe"]:.2f}%' + (f' vs {r["req_roe"]:.2f}% asked' if r.get("req_roe") is not None else "") + "</span>") if r.get("appr_roe") is not None else ""
        av.append(f'<div class="ar"><div class="ar-t"><a href="{root}utilities/#u-{E(r["ukey"])}">{E(re.sub(r"\s*\(.*?\)", "", r["utility"], count=1))}</a><small>{E(r["state"])} · {E(r["service"])} · {_fd(r["date"])}</small></div>'
                  f'<div class="ar-b" role="img" aria-label="Granted {M(r["appr_rev"])} of {M(r["req_rev"])} asked, {_r(s)} percent"><i style="width:{w:g}%"></i></div>'
                  f'<div class="ar-v"><b>{M(r["appr_rev"])}</b> of {M(r["req_rev"])} asked <span>({_r(s)}%)</span>{roe}</div></div>')
    return _set(out, "avg", "".join(av))

N_DEC, N_SHOW = 100, 25
def decisions(out, dec):
    """The newest decisions as plain rows, in the page script's columns; the script replaces them with the full,
    filterable table. Rows past the first 25 (class lt) and the notes (class dn) show only without scripts."""
    def n(v, d=1): return "–" if v is None else _fx(v, d)
    def p(v):
        if v is None: return "–"
        s = f"{v:.3f}"; return (s[:-1] if s.endswith("0") else s) + "%"
    byid = {r["id"]: r for r in dec}; ya = {}
    for r in dec:
        if r.get("appr_roe") is not None: ya.setdefault((r["date"][:4], r["service"]), []).append(r["appr_roe"])
    def last(r):
        if r.get("pv") is None: return ""
        o = byid[r["pv"]]["appr_roe"]; d = round(r["appr_roe"] - o, 2)
        return "<small>" + (f'{"up" if d > 0 else "down"} from {p(o)}' if d else "unchanged") + "</small>"
    def vs(r):
        a = ya.get((r["date"][:4], r["service"]), [])
        if r.get("appr_roe") is None or len(a) < 10: return "–"
        d = round(r["appr_roe"] - round(sum(a) / len(a), 2), 2)
        return f'{"+" if d > 0 else "−"}{abs(d):.2f} pts' if d else "Same"
    def mo(r):
        if not r.get("months"): return "–"
        m = _r(r["months"]); return "Under 1 month" if m < 1 else "1 month" if m == 1 else f"{m} months"
    rows, yr = [], None
    for i, r in enumerate(sorted(dec, key=lambda r: r["date"], reverse=True)[:N_DEC]):
        lt = " lt" if i >= N_SHOW else ""
        if r["date"][:4] != yr:
            yr = r["date"][:4]; k = sum(x["date"][:4] == yr for x in dec)
            rows.append(f'<tr class="mh{lt}"><th colspan="10" scope="colgroup">{yr}<small>{k} decision{"s" if k > 1 else ""}</small></th></tr>')
        share = f'<small>{"rate cut" if r["share"] < 0 else str(_r(r["share"])) + "% of ask"}</small>' if r.get("share") is not None else ""
        note = " ".join(x for x in (f'Equity ratio {n(r["appr_eq"])}%.' if r.get("appr_eq") is not None else "",
                                    f'Home bill {"-" if r["bill"] < 0 else "+"}${abs(r["bill"]):,.2f} a month.' if r.get("bill") is not None else "", E(r.get("note") or "")) if x)
        lab = f'<span class="tag press">Source: {E(r.get("src_kind") or "")}</span>' if r.get("src_type") == "press" else ""
        oc = "" if r.get("outcome") in (None, "Not stated") else " · " + E(r["outcome"].lower())
        dk = r.get("docket") or "–"
        rows.append(f'<tr class="cr{lt}"><td class="dd8">{_fd(r["date"])}</td><td class="ut"><a class="un" href="../utilities/{E(r["ukey"])}/">{E(r["utility"])}</a>'
                    f'<small>{E(r["state"])} · {E(r["service"])}{oc}</small>{lab}' + (f'<small class="dn">{note}</small>' if note else "") + "</td>"
                    f'<td class="n" data-l="Asked $M">{n(r.get("req_rev"))}</td><td class="n" data-l="Granted $M">{n(r.get("appr_rev"))}{share}</td><td class="n" data-l="ROE asked">{p(r.get("req_roe"))}</td>'
                    f'<td class="n ra" data-l="ROE allowed">{"–" if r.get("appr_roe") is None else "<b>" + p(r["appr_roe"]) + "</b>" + last(r)}</td><td class="n" data-l="vs US average">{vs(r)}</td><td class="n" data-l="Case length">{mo(r)}</td>'
                    f'<td class="dk{" long" if len(dk) > 16 else ""}"><a href="{E(r.get("url") or "")}">{E(dk)}</a></td><td class="ac"></td></tr>')
    rows.append(f'<tr class="lt"><td colspan="10">These are the newest {N_DEC} of {len(dec):,} decisions. All of them are in the '
                f'<a href="../downloads/us-rate-case-decisions.csv">CSV download</a> and on each utility page.</td></tr>')
    m = re.search(r'(<table id="dt">.*?<tbody>)(</tbody>)', out, re.S)
    assert m, "prerender: decisions table not found"
    out = out[:m.end(1)] + "".join(rows) + out[m.end(1):]
    return _set(out, "dcount", f"The newest of {len(dec):,} decisions")

def calendar(out, cal):
    """Same columns and month groups as the page script, which replaces these rows on load."""
    def p(v): return "–" if v is None else f"{v:.2f}%"
    rows, last = [], None
    for c in sorted(cal, key=lambda c: c.get("due") or "9999"):
        g = f"{datetime.date.fromisoformat(c['due'][:7] + '-01'):%B %Y}" if c.get("due") else "No decision date published"
        if g != last:
            rows.append(f'<tr class="mh"><th colspan="9" scope="colgroup">{g}</th></tr>'); last = g
        up = sorted((e for e in c.get("events", []) if e["d"] >= datetime.date.today().isoformat()), key=lambda e: e["d"])
        nx = f'<b>{_fd(up[0]["d"])}</b> {E(up[0]["what"])}' if up else "–"
        rows.append(f'<tr class="cr"><td class="due"><b>{_fd(c.get("due"))}</b><small>{E(c.get("due_note") or "")}</small></td>'
                    f'<td class="ut"><b>{E(c["utility"])}</b><small>{E(c["state"])} · {E(c["service"])} · filed {_fd(c.get("filed"))}</small></td><td class="nd">{nx}</td>'
                    f'<td class="n">{"–" if c.get("req_rev") is None else _fx(c["req_rev"])}</td><td class="n">{p(c.get("cur_roe"))}</td><td class="n">{p(c.get("req_roe"))}</td><td class="n pr">{p(c.get("pred"))}</td>'
                    f'<td class="dk"><a href="{E(c.get("url") or "")}">{E(c.get("docket") or "–")}</a></td><td></td></tr>')
    out = _set(out, "cal", "".join(rows))
    return _set(out, "ccount", f"{len(cal)} of {len(cal)} pending cases") if 'id="ccount"' in out else out

def fill(out, slug, dec, cal, root):
    if slug == "home": return home(out, dec, cal, root)
    if slug == "decisions": return decisions(out, dec)
    if slug == "calendar": return calendar(out, cal)
    return out
