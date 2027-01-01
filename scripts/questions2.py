"""Second set of Common questions pages. Same layout as questions.py, and every figure is worked out at build time."""
import re, html as H
import seo_pages as S
import questions as Q
E = H.escape
med, _pc, _by, _yr, _bars, _state = Q.med, Q._pc, Q._by, Q._yr, Q._bars, Q._state
ENDED = ("Settled", "Partly settled", "Fully litigated")
def _big(v): return f"${v / 1000:,.1f} billion" if v >= 1000 else f"${v:,.0f} million" if v >= 100 else f"${v:,.1f} million"
def _mean(v): return sum(v) / len(v)
def _util(root, ix, r):
    n = E(re.sub(r"\s*\(.*?\)", "", r["utility"]).strip())
    return f'<a href="{root}utilities/{r["ukey"]}/{ix}">{n}</a>'

def q_what(dec, root, ix, updated, cal, coms):
    sh = [r["share"] for r in dec if r.get("share") is not None]
    mo = [r["months"] for r in dec if r.get("months") and not {"Project step", "Formula rates and annual adjusters"} & set(r.get("tags") or [])]
    en = [r for r in dec if r["outcome"] in ENDED]; st = sum(1 for r in en if r["outcome"] != "Fully litigated")
    lead = ("<b>A rate case is the formal review in which a utility asks its regulator to change the rates customers pay.</b> A state commission checks the utility's costs, hears from other parties and decides how much the utility may collect.")
    ex = max((r for r in dec if r["date"] >= f"{int(updated[:4]) - 1}{updated[4:]}" and r.get("src_type") != "press" and r.get("share") is not None and 0 < r["share"] < 100 and r.get("appr_roe") and r.get("req_roe") and r.get("months") and re.match(r"^\d{4}-\d{2}-\d{2}$", r.get("filed") or "")), key=lambda r: r["req_rev"], default=None)
    first = " for the first year" if ex and "Multi-year rate plan" in (ex.get("tags") or []) else ""
    exh = (f'<h2>An example</h2><p>{_util(root, ix, ex)} in {E(ex["_sn"])} filed {"an" if ex["service"] == "Electric" else "a"} {ex["service"].lower()} rate case on {S._d(ex["filed"])}. It asked for {_big(ex["req_rev"])} more a year and a {S._p(ex["req_roe"])} return on equity. '
           f'On {S._d(ex["date"])}, about {round(ex["months"])} months later, it was granted {_big(ex["appr_rev"])}{first} and {S._p(ex["appr_roe"])}. <a href="{E(ex["url"])}" rel="noopener">Source</a></p>') if ex else ""
    body = (f"<p>{lead}</p>"
            "<h2>What the commission decides</h2><p>Most cases come down to two questions: how much money the utility needs in a year, and who pays it.</p>"
            "<ul><li><b>The yearly total.</b> This covers approved running costs, depreciation, taxes and a return on the money invested in the system. It is called the revenue requirement.</li>"
            "<li><b>The return.</b> The utility earns a set percentage on its investment, called the rate base. The part for shareholders is the return on equity, or ROE.</li>"
            "<li><b>The split.</b> The commission decides how much homes, businesses and industry each pay, and how rates are designed.</li></ul>"
            '<p>The return is not guaranteed. In the words of the <a href="https://kcc.ks.gov/electric/how-rates-are-set" rel="noopener">Kansas commission</a>, the utility is "simply allowed a reasonable opportunity to earn it."</p>'
            "<h2>The steps</h2><ol><li>The utility files its request, with testimony and figures to support it.</li><li>The commission usually puts the new rates on hold while it reviews them.</li>"
            "<li>Commission staff, consumer advocates and large customers study the filing and give their own recommendations.</li><li>The parties settle, or argue the case at hearings.</li>"
            "<li>The commissioners issue an order, and the new rates take effect. A party that disagrees can ask for a second look or go to court.</li></ol>"
            '<p>The details differ by state. <a href="https://psc.ga.gov/how-does-the-commission-decide-a-rate-case/" rel="noopener">Georgia</a> and <a href="https://www.utc.wa.gov/utc-utility-ratemaking-process-explained" rel="noopener">Washington</a> each explain their own process.</p>'
            "<h2>How rate cases usually end</h2>"
            f'<ul><li>Utilities are typically granted <a href="{root}publications/share-of-rate-increase-granted/{ix}">about {_pc(med(sh))} of the increase they ask for</a>.</li>'
            f'<li>A case typically takes <a href="{root}publications/how-long-does-a-rate-case-take/{ix}">about {round(med(mo))} months</a>.</li>'
            f'<li>About {_pc(st / len(en) * 100)} of cases are <a href="{root}publications/how-often-do-rate-cases-settle/{ix}">settled in whole or in part</a>.</li></ul>'
            + exh +
            '<h2>Can customers have a say?</h2><p>Yes. Commissions generally take written comments and hold public hearings. In <a href="https://www.utc.wa.gov/utc-utility-ratemaking-process-explained" rel="noopener">Washington</a>, for example, customer comments become part of the evidence in the case. Your commission\'s website explains how to comment, and each of our '
            f'<a href="{root}states/{ix}">state pages</a> links to it.</p>')
    how = f"The typical results are medians and shares from our own {len(dec):,} electric and gas decisions. The description of the process comes from the commission pages linked above."
    return dict(lead=lead, body=body, how=how, seo="What is a utility rate case? A plain-English guide",
                desc=f"A rate case is how a utility asks its regulator to change rates. What gets decided, the steps, how long it takes and how cases end, with figures from {len(dec):,} decisions.",
                blurb="What gets decided, the steps, and how cases usually end.", rel=[("calendar/", "", "Pending rate cases"), ("decisions/", "", "Every decision in our database")])

def q_pending(dec, root, ix, updated, cal, coms):
    sn = {c["code"]: c["state"] for c in coms}
    up = [c for c in cal if (c.get("req_rev") or 0) > 0]; tot = sum(c["req_rev"] for c in up)
    down = sum(1 for c in cal if (c.get("req_rev") or 0) < 0); no = sum(1 for c in cal if c.get("req_rev") is None)
    keys = {r["ukey"]: r for r in dec}; by = _by(cal, lambda c: sn.get(c["state"], c["state"]))
    top = max(up, key=lambda c: c["req_rev"])
    lead = (f"<b>We track {len(cal)} electric and gas rate cases that are waiting for a decision, in {len(by)} states.</b> In {len(up)} of them the utility has asked for a stated increase. Together those requests come to ${tot / 1000:,.1f} billion a year.")
    def name(c):
        k = S._slug(re.sub(r"\s*\(.*?\)", "", c["utility"])); n = E(c["utility"])
        return f'<a href="{root}utilities/{k}/{ix}">{n}</a>' if k in keys else n
    def due(c):
        d = c.get("due") or ""
        return S._ym(d[:7]) if d else "No set date"
    est = lambda c: "<small>our estimate</small>" if c.get("due") and re.match(r"\s*estimate", c.get("due_note") or "", re.I) else ""
    tb = ""
    for s in sorted(by):
        for i, c in enumerate(sorted(by[s], key=lambda c: -(c.get("req_rev") or -1e9))):
            v = c.get("req_rev"); a = "Not stated" if v is None else S._bm(v) + ("<small>a rate cut</small>" if v < 0 else "")
            tb += f'<tr><td>{_state(root, ix, s) if i == 0 else f"<span class=\"vh\">{E(s)}</span>"}</td><td>{name(c)}<small>{E(c["service"])}, filed {S._d(c["filed"]) if len(c.get("filed") or "") == 10 else S._ym(c.get("filed"))}</small></td><td class="n"><b>{a}</b></td><td>{due(c)}{est(c)}</td></tr>'
    big = sorted(up, key=lambda c: -c["req_rev"])[:10]
    body = (f"<p>{lead}</p><p>The largest is {E(re.sub(r'\s*\(.*?\)', '', top['utility']))} in {E(sn[top['state']])}, at {S._bm(top['req_rev'])} a year. Asking is not getting: utilities are typically granted "
            f'<a href="{root}publications/share-of-rate-increase-granted/{ix}">about {_pc(med([r["share"] for r in dec if r.get("share") is not None]))} of what they ask for</a>.</p>'
            "<h2>The ten largest requests</h2>" + _bars(("Utility", "Asked for a year", "State"), [(name(c), c["req_rev"], S._bm(c["req_rev"]), E(c["state"])) for c in big], big[0]["req_rev"])
            + f'<h2>All pending cases by state</h2><div class="scroll"><table class="ptab qx pend"><thead><tr><th>State</th><th>Utility</th><th class="n">Asked for a year</th><th>Decision expected</th></tr></thead><tbody>{tb}</tbody></table></div>'
            + f'<p>For hearings, ROEs and sources, see the <a href="{root}calendar/{ix}">rate case calendar</a>.</p>')
    how = ("These are the pending cases we know of, not every case in the country. For multi-year plans the amount is the first year. "
           + (f"{no} cases state no total amount" if no else "") + (" and " if no and down else "") + (f"{down} ask for a rate cut" if down else "") + ("; they are not in the total." if no or down else ""))
    return dict(lead=lead, body=body, how=how, seo="Which utilities are asking for rate increases now?",
                desc=f"{len(cal)} pending US electric and gas rate cases by state: how much each utility is asking for and when a decision is expected. Requests total ${tot / 1000:,.1f} billion a year.",
                blurb=f"{len(cal)} pending cases by state, asking for ${tot / 1000:,.1f} billion a year in all.", rel=[("calendar/", "", "Rate case calendar, with hearings and sources"), ("tools/", "#billcalc", "Bill impact calculator")])

def q_roe(dec, root, ix, updated, cal, coms):
    import prerender; y0 = str(int(prerender.latest_roe(dec)[0]) - 4)  # five years up to the newest one with at least 10 decisions
    R = [r for r in dec if r.get("appr_roe") is not None and _yr(r) >= y0]
    us = _mean([r["appr_roe"] for r in R]); g = _by(R, lambda r: r["_sn"])
    st = sorted(((k, x) for k, x in g.items() if len(x) >= 5), key=lambda t: (-round(_mean([r["appr_roe"] for r in t[1]]), 2), t[0]))
    m = lambda x: _mean([r["appr_roe"] for r in x]); (a, ax), (b, bx), (z, zx) = st[0], st[1], st[-1]
    lead = (f"<b>{E(a)} has allowed the highest average return on equity since {y0}, at {m(ax):.2f}%.</b> {E(b)} is next at {m(bx):.2f}%. {E(z)} is lowest at {m(zx):.2f}%. The US average is {us:.2f}%, from {len(R)} decisions.")
    def cell(x, s):
        v = [r["appr_roe"] for r in x if r["service"] == s]; return f'<td class="n">{_mean(v):.2f}%<small>{S._pl(len(v), "decision")}</small></td>' if v else '<td class="n">–</td>'
    rows = "".join(f'<tr><td>{_state(root, ix, k)}</td><td class="n"><b>{m(x):.2f}%</b><small>{S._pl(len(x), "decision")}</small></td>{cell(x, "Electric")}{cell(x, "Gas")}</tr>' for k, x in st)
    body = (f"<p>{lead}</p><p>Return on equity, or ROE, is the profit rate a commission sets for shareholders' money. It is a target and not a guarantee.</p>"
            f'<h2>Average allowed ROE by state since {y0}</h2><p>States with at least five decisions that set an ROE.</p>'
            f'<div class="scroll"><table class="ptab qx"><thead><tr><th>State</th><th class="n">All</th><th class="n">Electric</th><th class="n">Gas</th></tr></thead><tbody>{rows}</tbody></table></div>'
            "<h2>Reading the ranking</h2><ul><li>A higher ROE alone does not mean higher bills. Bills also depend on how much the utility has invested, its running costs and how much power or gas a home uses.</li>"
            "<li>Some averages rest on only a few decisions, so one case can move a state several places.</li><li>Many settlements state no ROE. Those cases are not in the averages.</li></ul>")
    how = f"We take the simple average of the ROE allowed in each electric or gas decision since January {y0} that sets one. {Q._press(R)}"
    return dict(lead=lead, body=body, how=how, seo="Which states allow utilities the highest ROE?",
                desc=f"Average allowed return on equity by state since {y0}, electric and gas. {a} is highest at {m(ax):.2f}% and {z} lowest at {m(zx):.2f}%, against a US average of {us:.2f}%.",
                blurb=f"{E(a)}, at {m(ax):.2f}% on average since {y0}. The US average is {us:.2f}%. With {len(st)} states ranked.", rel=[("states/", "#scorecards", "Allowed ROE on a map"), ("tools/", "#exhibit", "Build a peer table of allowed ROEs")])

def q_settle(dec, root, ix, updated, cal, coms):
    R = [r for r in dec if r["outcome"] in ENDED]; n = len(R); c = {o: sum(1 for r in R if r["outcome"] == o) for o in ENDED}
    sett = lambda x: sum(1 for r in x if r["outcome"] != "Fully litigated") / len(x) * 100
    lead = (f"<b>About {_pc(sett(R))} of US electric and gas rate cases end in a settlement, in whole or in part.</b> That is based on {n:,} decisions since {min(map(_yr, R))} where we know how the case ended.")
    y = _by(R, _yr); s = sorted(((k, x) for k, x in _by(R, lambda r: r["_sn"]).items() if len(x) >= 15), key=lambda t: -sett(t[1]))
    pick = lambda o, k: [r[k] for r in R if r["outcome"] == o and r.get(k) is not None]
    a, b = pick("Settled", "share"), pick("Fully litigated", "share")
    roe = lambda o: len(pick(o, "appr_roe")) / c[o] * 100
    ma, mb = _pc(med(a)), _pc(med(b))
    got = (f"The amount is about the same either way. Utilities were granted a median {ma} of their request both in settled cases ({len(a):,} decisions) and in fully litigated ones ({len(b):,})." if ma == mb else
           f"Utilities were granted a median {ma} of their request in settled cases ({len(a):,} decisions) and {mb} in fully litigated ones ({len(b):,}). That does not show that settling causes the difference, since the cases themselves differ.")
    body = (f"<p>{lead}</p><p>In a settlement, the utility and the other parties agree on a result and ask the commission to approve it. The commission can still change or reject the deal.</p>"
            "<h2>How cases end</h2>" + _bars(("Outcome", "Share of cases", "Decisions"), [(o, c[o] / n * 100, _pc(c[o] / n * 100), f"{c[o]:,}") for o in ENDED], 100 * max(c.values()) / n)
            + "<h2>What changes when a case settles</h2>"
            + f"<ul><li>{got}</li>"
            + f"<li>Settlements say less about how the figure was reached. {_pc(roe('Settled'))} of the settled cases in our data state an allowed ROE, against {_pc(roe('Fully litigated'))} of fully litigated ones.</li></ul>"
            + "<h2>Year by year</h2>" + _bars(("Year", "Settled, in whole or part", "Decisions"), [(f"{k}{' (so far)' if k == updated[:4] else ''}", sett(y[k]), _pc(sett(y[k])), len(y[k])) for k in sorted(y, reverse=True)], 100)
            + "<h2>By state</h2><p>States with at least 15 decisions where we know how the case ended.</p>" + _bars(("State", "Settled, in whole or part", "Decisions"), [(_state(root, ix, k), sett(x), _pc(sett(x)), len(x)) for k, x in s], 100))
    how = f"We label a case settled, partly settled or fully litigated as the source describes it. {len(dec) - n} of our {len(dec):,} decisions don't say, and are left out. {Q._press(R)}"
    return dict(lead=lead, body=body, how=how, seo="How often do utility rate cases settle?",
                desc=f"About {_pc(sett(R))} of US electric and gas rate cases settle in whole or in part, based on {n:,} decisions. See the share by year and state, and what utilities get.",
                blurb=f"About {_pc(sett(R))} of the time, in whole or in part, based on {n:,} decisions. By year and state.", rel=[("states/", "#scorecards", "State commission scorecards"), ("decisions/", "", "Every decision, with its outcome")])

QS = [("what-is-a-rate-case", "What is a utility rate case?", q_what),
      ("pending-utility-rate-increases", "Which utilities are asking for rate increases now?", q_pending),
      ("highest-allowed-roe-by-state", "Which states allow utilities the highest ROE?", q_roe),
      ("how-often-do-rate-cases-settle", "How often do utility rate cases settle?", q_settle)]
