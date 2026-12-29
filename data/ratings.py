"""Credit ratings and outlooks, keyed by utility key (as used in #u-<key>).
Rule: take ratings ONLY from the utility's or parent's own disclosures (investor relations page,
10-K, investor presentation). Never copy from rating agency websites or databases.
Each entry: (moodys, sp, fitch) as short strings incl. outlook; basis = which rating is shown;
asof = date the company states (or when we read the page if it gives none); src/url = company source.
Kept on the page only (not in the Excel/CSV downloads) until redistribution is checked."""
_DUKE = dict(src="Duke Energy investor relations, credit ratings page", url="https://duke-energy.com/investor-relations/credit-ratings",
             asof="Dec 21, 2026 (page read; no date given)", basis="senior secured")
_EXC = dict(basis="senior secured", asof="Jul 15, 2026", src="Exelon investor relations, fixed income page", url="https://investors.exeloncorp.com/fixed-income-investors")
_AEP = dict(basis="senior unsecured", asof="Mar 2026", src="AEP investor relations, credit ratings sheet", url="https://docs.aep.com/docs/investors/fixedincome/CreditRatingsMarch26.pdf")
_XEL = dict(basis="senior secured", asof="Jul 2026", src="Xcel Energy investor fact book", url="https://s202.q4cdn.com/586283047/files/doc_downloads/2026/07/Xcel-Energy-Investor-Fact-Book-2025-July-Version.pdf")
_ATO = dict(basis="senior unsecured", asof="Aug 5, 2026",
            src="Atmos Energy analyst update, Sep 2026, page 31", url="https://s201.q4cdn.com/158157484/files/doc_presentations/2026/Sep/11/Sep26-Analyst-Update.pdf")
_WEC = dict(asof="Jul 29, 2026", src="WEC Energy Group Q2 2026 earnings package, credit ratings page",
            url="https://s22.q4cdn.com/994559668/files/doc_earnings/2026/q2/generic/2026-Q2-WEC-Earnings-Package-Final.pdf")
_FE = dict(asof="Oct 27, 2026", src="FirstEnergy investor relations, current credit ratings sheet",
           url="https://s27.q4cdn.com/655807321/files/content_files/Current-Credit-Ratings-10-27-2026.pdf")
def _q(co, url, asof): return dict(src=f"{co} 10-Q, liquidity section", url=url, asof=asof)
_CNP = _q("CenterPoint Energy", "https://www.sec.gov/Archives/edgar/data/48732/000113031026000048/cnp-20260930.htm", "Oct 21, 2026")
_CERC = dict(_CNP, basis="senior unsecured", moodys="A2, stable", sp="BBB+, stable", fitch="A-, stable")
_OGS = dict(_q("ONE Gas", "https://www.sec.gov/Archives/edgar/data/1587732/000158773226000052/ogs-20260930.htm", "Sep 30, 2026"),
            basis="long-term", moodys="A3, stable", sp="A-, stable", fitch="")
_SR = dict(src="Spire 10-K for the year to Sep 30, 2026, liquidity section", url="https://www.sec.gov/Archives/edgar/data/3146/000119312526465248/sr-20260930.htm", asof="Nov 17, 2026 (10-K)")
_SRMO = dict(_SR, basis="senior secured", moodys="A1, stable", sp="A, stable", fitch="")
_TX = _q("TXNM Energy", "https://www.sec.gov/Archives/edgar/data/22767/000110842626000070/pnm-20260930.htm", "Oct 23, 2026")
def _k(co, url, filed, extra=""): return dict(src=f"{co} 10-K for 2025, liquidity section{extra}", url=url, asof=f"{filed} (10-K)")
_PPL = _k("PPL", "https://www.sec.gov/Archives/edgar/data/55387/000092222426000008/ppl-20251231.htm", "Feb 20, 2026")
_LNT = _k("Alliant Energy", "https://www.sec.gov/Archives/edgar/data/52485/000035254126000007/lnt-20251231.htm", "Feb 20, 2026")
_AEE = _k("Ameren", "https://www.sec.gov/Archives/edgar/data/18654/000100291026000009/aee-20251231.htm", "Feb 18, 2026")
_ES = _k("Eversource", "https://www.sec.gov/Archives/edgar/data/13372/000162828026008461/es-20251231.htm", "Feb 17, 2026", "; Fitch outlooks moved to stable on Aug 14, 2026 per its Sep 30, 2026 10-Q")
_ED = _k("Con Edison", "https://www.sec.gov/Archives/edgar/data/23632/000104786226000031/ed-20251231.htm", "Feb 19, 2026")
_UTL = dict(src="Unitil 10-Q, liquidity section", url="https://www.sec.gov/Archives/edgar/data/755001/000075500126000038/utl-20260930.htm", asof="Sep 30, 2026 (10-Q)", basis="long-term", fitch="", moodys="Baa1", sp="BBB+")
_ETR = dict(src="Entergy Q2 2026 earnings presentation, credit ratings slide", url="https://s201.q4cdn.com/714390239/files/doc_financials/2026/q2/2Q26-Presentation.pdf", asof="Jun 2026", basis="senior secured", fitch="")
_EVRG = dict(src="Evergy 10-K for 2025, liquidity section", url="https://www.sec.gov/Archives/edgar/data/54476/000171126926000017/evrg-20251231.htm", asof="Feb 18, 2026 (10-K)", basis="senior secured", fitch="")
_SRE = dict(src="Sempra 10-K for 2025, credit ratings section", url="https://www.sec.gov/Archives/edgar/data/86521/000103220826000010/sre-20251231.htm", asof="Dec 31, 2025 (10-K)", basis="issuer")
_NG = dict(basis="long-term", asof="Nov 5, 2026", src="National Grid investor relations, credit ratings page", url="https://www.nationalgrid.com/investors/debt-investors/credit-ratings")
def _fwp(co, url, day, basis): return dict(src=f"{co} bond term sheet filed with the SEC (expected ratings)", url=url, asof=day, basis=basis)
_PAC = dict(_fwp("PacifiCorp", "https://www.sec.gov/Archives/edgar/data/75594/000110465926033405/tm268502d3_fwp.htm", "Mar 23, 2026", "first mortgage bonds"), moodys="A3, negative", sp="BBB+, negative", fitch="")
RATINGS = {
 "hawaiian-electric": dict(src="Hawaiian Electric, key performance metrics: financial", url="https://www.hawaiianelectric.com/about-us/key-performance-metrics/financial", asof="Jul 22, 2026 (latest action listed)", basis="issuer", moodys="Ba1, stable", sp="BB-, stable", fitch="BB-, positive"),
 "midamerican-energy": dict(_fwp("MidAmerican Energy", "https://www.sec.gov/Archives/edgar/data/928576/000119312525262760/d33959dfwp.htm", "Nov 3, 2025", "first mortgage bonds"), moodys="Aa2, stable", sp="A, stable", fitch=""),
 "georgia-power": dict(_fwp("Georgia Power", "https://www.sec.gov/Archives/edgar/data/41091/000004109126000012/gpc2026bfixedratefwp.htm", "May 19, 2026", "senior unsecured"), moodys="A3, stable", sp="A, stable", fitch="A, stable"),
 "alabama-power": dict(_fwp("Alabama Power", "https://www.sec.gov/Archives/edgar/data/3153/000000315325000022/apc2025csnfwp.htm", "Sep 2, 2025", "senior unsecured"), moodys="A1, stable", sp="A, stable", fitch="A+, stable"),
 "mississippi-power": dict(_fwp("Mississippi Power", "https://www.sec.gov/Archives/edgar/data/66904/000006690426000004/mpc2026aqrpnotesfwp.htm", "Feb 27, 2026", "senior unsecured"), moodys="A3, stable", sp="A-, stable", fitch="A, stable"),
 "dte-electric": dict(_fwp("DTE Electric", "https://www.sec.gov/Archives/edgar/data/28385/000119312526463669/d175221dfwp.htm", "Nov 16, 2026", "mortgage bonds"), moodys="Aa3, negative", sp="A, stable", fitch="A+, stable"),
 "pacific-power": _PAC, "rocky-mountain-power": _PAC,
 "nevada-power": dict(_fwp("Nevada Power", "https://www.sec.gov/Archives/edgar/data/71180/000110465926129136/tm2629719d3_fwp.htm", "Nov 17, 2026", "mortgage bonds"), moodys="A2, stable", sp="A, stable", fitch=""),
 "sierra-pacific-power": dict(_fwp("Sierra Pacific Power", "https://www.sec.gov/Archives/edgar/data/90144/000110465926133373/tm2630582d4_fwp.htm", "Dec 1, 2026", "mortgage bonds"), moodys="A3, stable", sp="A, stable", fitch=""),
 "tampa-electric": dict(src="Tampa Electric 10-K for 2025, risk factors", url="https://www.sec.gov/Archives/edgar/data/96271/000119312526062314/ck0000096271-20251231.htm", asof="Feb 23, 2026 (10-K)", basis="senior unsecured", moodys="A3", sp="BBB+", fitch="A"),
 "aep-texas": dict(_AEP, moodys="Baa3, stable", sp="BBB+, stable", fitch="BBB+, stable"),
 "baltimore-gas-and-electric": dict(_EXC, basis="senior unsecured", moodys="A3, stable", sp="A-, stable", fitch=""),
 "delmarva-power-light": dict(_EXC, moodys="A2, positive", sp="A, stable", fitch=""),
 "atlantic-city-electric": dict(_EXC, moodys="A2, stable", sp="A, stable", fitch=""),
 "massachusetts-electric": dict(_NG, moodys="Baa1, stable", sp="BBB+, stable", fitch="not rated"),
 "boston-gas": dict(_NG, moodys="Baa1, stable", sp="BBB+, stable", fitch="not rated"),
 "brooklyn-union-gas": dict(_NG, moodys="Baa2, positive", sp="BBB+, stable", fitch="BBB+, stable"),
 "keyspan-gas-east": dict(_NG, moodys="Baa1, stable", sp="BBB+, stable", fitch="A-, stable"),
 "kentucky-power": dict(_AEP, moodys="Baa3, stable", sp="BBB, stable", fitch="BBB+, stable"),
 "duke-energy-ohio": dict(_DUKE, asof="Dec 29, 2026 (page read; no date given)", moodys="A2, stable", sp="A, stable", fitch=""),
 "piedmont-natural-gas": dict(_DUKE, asof="Dec 29, 2026 (page read; no date given)", basis="senior unsecured", moodys="A3, stable", sp="BBB+, stable", fitch=""),
 "oncor-electric-delivery": dict(src="Oncor 10-Q, liquidity section", url="https://www.sec.gov/Archives/edgar/data/1193311/000119331126000026/c311-20260930x10q.htm", asof="Nov 5, 2026", basis="senior secured", moodys="A2, stable", sp="A, stable", fitch="A, stable"),
 "evergy-kansas-central": dict(_EVRG, moodys="A2, stable", sp="A, stable"),
 "evergy-kansas-metro": dict(_EVRG, moodys="A2, stable", sp="A, stable"),
 "evergy-missouri-metro": dict(_EVRG, moodys="A2, stable", sp="A, stable"),
 "evergy-missouri-west": dict(_EVRG, moodys="Baa1, stable", sp="A, stable"),
 "san-diego-gas-electric": dict(_SRE, moodys="A3, stable", sp="BBB+, stable", fitch="BBB+, stable"),
 "southern-california-gas": dict(_SRE, basis="issuer (Moody's: senior unsecured)", moodys="A2, stable", sp="A-, stable", fitch="A, stable"),
 "entergy-arkansas": dict(_ETR, moodys="A2, stable", sp="A, stable"),
 "entergy-louisiana": dict(_ETR, moodys="A2, stable", sp="A, stable"),
 "entergy-mississippi": dict(_ETR, moodys="A2, stable", sp="A, stable"),
 "entergy-new-orleans": dict(_ETR, moodys="Baa2, stable", sp="BBB, stable"),
 "entergy-texas": dict(_ETR, moodys="A3, stable", sp="A, stable"),
 "dominion-energy-south-carolina": dict(src="Dominion Energy investor relations, DESC credit rating summary", url="https://investors.dominionenergy.com/fixed-income/south-carolina-electric-and-gas/default.aspx", asof="Dec 29, 2026 (page read; no date given)", basis="first mortgage bonds", moodys="A2, stable", sp="A, stable", fitch="A+, stable"),
 "southwestern-public-service": dict(_XEL, moodys="A3", sp="A-", fitch="A-"),
 "northern-states-power-wisconsin": dict(_XEL, moodys="A1", sp="A", fitch="A+"),
 "fitchburg-gas-and-electric": _UTL, "unitil-energy-systems": _UTL, "northern-utilities": _UTL,
 "puget-sound-energy": dict(src="Puget Energy 10-Q, liquidity section", url="https://www.sec.gov/Archives/edgar/data/81100/000108539226000020/psd-20260930.htm", asof="Sep 30, 2026 (10-Q)", basis="long-term", moodys="Baa1, stable", sp="BBB, stable", fitch="BBB+, stable"),
 "new-jersey-natural-gas": dict(src="New Jersey Resources 10-Q, liquidity section", url="https://www.sec.gov/Archives/edgar/data/356309/000035630926000037/njr-20260630.htm", asof="Jun 30, 2026 (10-Q)", basis="senior secured", moodys="A1, stable", sp="", fitch="A+, stable"),
 "ppl-electric-utilities": dict(_PPL, basis="senior secured", moodys="A1", sp="A+", fitch=""),
 "louisville-gas-and-electric": dict(_PPL, basis="senior secured", moodys="A1", sp="A", fitch=""),
 "kentucky-utilities": dict(_PPL, basis="senior secured", moodys="A1", sp="A", fitch=""),
 "rhode-island-energy": dict(_PPL, src="PPL 10-K for 2025; Moody's outlook per its Sep 30, 2026 10-Q", basis="senior unsecured", moodys="A3, negative (May 2026)", sp="A-", fitch=""),
 "interstate-power-and-light": dict(_LNT, basis="issuer", moodys="Baa1, stable", sp="BBB+, stable", fitch=""),
 "wisconsin-power-and-light": dict(_LNT, basis="issuer", moodys="Baa1, stable", sp="A-, stable", fitch=""),
 "ameren-missouri": dict(_AEE, basis="secured", moodys="A2", sp="A", fitch=""),
 "ameren-illinois": dict(_AEE, basis="secured", moodys="A1", sp="A", fitch=""),
 "connecticut-light-power": dict(_ES, basis="senior secured", moodys="A2, stable", sp="A, stable", fitch="A+, stable (Aug 2026)"),
 "public-service-co-of-new-hampshire": dict(_ES, basis="senior secured", moodys="A1, stable", sp="A, stable", fitch="A+, stable (Aug 2026)"),
 "nstar-electric": dict(_ES, basis="senior unsecured", moodys="A2, negative", sp="A-, stable", fitch="A, stable (Aug 2026)"),
 "consolidated-edison": dict(_ED, basis="senior unsecured", moodys="A3", sp="A-", fitch="A-"),
 "orange-and-rockland-utilities": dict(_ED, basis="senior unsecured", moodys="Baa1", sp="A-", fitch="A-"),
 "florida-power-light": dict(_k("NextEra Energy", "https://www.sec.gov/Archives/edgar/data/37634/000075330826000015/nee-20251231.htm", "Feb 13, 2026"), basis="first mortgage bonds", moodys="Aa2", sp="A+", fitch="AA-"),
 "avista-utilities": dict(_k("Avista", "https://www.sec.gov/Archives/edgar/data/104918/000119312526067872/ava-20251231.htm", "Feb 24, 2026"), basis="senior secured", moodys="A3", sp="A-", fitch=""),
 "arizona-public-service": dict(src="Pinnacle West 10-Q, liquidity section", url="https://www.sec.gov/Archives/edgar/data/7286/000076462226000050/pnw-20260930.htm", asof="Sep 30, 2026", basis="senior unsecured", moodys="Baa1, stable", sp="BBB+, stable", fitch="A-, stable"),
 "oklahoma-gas-and-electric": dict(_k("OGE Energy", "https://www.sec.gov/Archives/edgar/data/74145/000119312526055414/oge-20251231.htm", "Feb 17, 2026", "; Moody's outlook moved to stable on Apr 20, 2026 per its Sep 30, 2026 10-Q"), basis="senior notes", moodys="A3, stable (Apr 2026)", sp="A-, negative", fitch="A, stable"),
 "southwest-gas": dict(_k("Southwest Gas Holdings", "https://www.sec.gov/Archives/edgar/data/92416/000169211526000062/swx-20251231.htm", "Feb 25, 2026"), basis="senior unsecured", moodys="Baa1, stable", sp="BBB+, stable", fitch="A-, stable"),
 "centerpoint-energy-houston-electric": dict(_CNP, basis="senior secured", moodys="A2, stable", sp="A, stable", fitch="A, stable"),
 "centerpoint-energy-arkla": _CERC, "centerpoint-energy-entex": _CERC, "centerpoint-energy-minnesota-gas": _CERC, "centerpoint-energy-texas-gas": _CERC,
 "centerpoint-energy-indiana-south": dict(_CNP, basis="senior secured", moodys="A1, stable", sp="A, stable", fitch=""),
 "centerpoint-energy-indiana-north": dict(_CNP, basis="senior unsecured", moodys="", sp="BBB+, stable", fitch=""),
 "nipsco": dict(_q("NiSource", "https://www.sec.gov/Archives/edgar/data/1111711/000111171126000100/nix-20260930.htm", "Sep 30, 2026"), basis="long-term", moodys="Baa1, stable", sp="BBB+, stable", fitch="BBB, stable"),
 "southern-california-edison": dict(_q("Edison International", "https://www.sec.gov/Archives/edgar/data/92103/000082705226000073/eix-20260930.htm", "Oct 22, 2026"), basis="issuer", moodys="Baa1, stable", sp="BBB-, negative", fitch="BBB, negative"),
 "idaho-power": dict(_q("IDACORP", "https://www.sec.gov/Archives/edgar/data/49648/000105787726000137/ida-20260930.htm", "Oct 2026"), basis="senior secured", moodys="A3, stable", sp="A-, stable", fitch=""),
 "portland-general-electric": dict(_q("Portland General Electric", "https://www.sec.gov/Archives/edgar/data/784977/000119312526436451/por-20260930.htm", "Sep 30, 2026"), basis="senior secured", moodys="A1, stable", sp="A, stable", fitch=""),
 "black-hills-power": dict(_q("Black Hills Corp.", "https://www.sec.gov/Archives/edgar/data/1130464/000119312526449130/bkh-20260930.htm", "Nov 2026"), basis="senior secured", moodys="", sp="A", fitch=""),
 "oklahoma-natural-gas": _OGS, "kansas-gas-service": _OGS, "texas-gas-service": _OGS,
 "spire-missouri": dict(_SRMO, basis="senior secured"), "spire-missouri-east": _SRMO, "spire-missouri-west": _SRMO,
 "spire-alabama": dict(_SR, basis="senior unsecured", moodys="A2, stable", sp="BBB+, stable", fitch=""),
 "public-service-co-of-new-mexico": dict(_TX, basis="issuer", moodys="Baa2", sp="BBB", fitch=""),
 "texas-new-mexico-power": dict(_TX, basis="issuer", moodys="Baa1", sp="BBB+", fitch=""),
 "otter-tail-power": dict(_q("Otter Tail Corp.", "https://www.sec.gov/Archives/edgar/data/1466593/000146659326000081/ottr-20260930.htm", "Sep 30, 2026"), basis="issuer", moodys="Baa1, stable", sp="BBB+, stable", fitch="BBB+, stable"),
 "wisconsin-electric-power": dict(_WEC, basis="senior unsecured", moodys="A2", sp="A-", fitch="A+"),
 "wisconsin-public-service": dict(_WEC, basis="senior unsecured", moodys="A2", sp="A-", fitch="A+"),
 "wisconsin-gas": dict(_WEC, basis="senior unsecured", moodys="A3", sp="A", fitch="A"),
 "peoples-gas-light-coke": dict(_WEC, basis="senior secured", moodys="Aa3", sp="", fitch="A+"),
 "pacific-gas-and-electric": dict(moodys="Baa1, positive", sp="BBB, positive", fitch="BBB+, stable", basis="senior secured",
     asof="Dec 29, 2026 (page read; no date given)", src="PG&E investor relations, fixed income page", url="https://pge.q4web.com/-PGE-Investors-Fixed-Income/Fixed-Income"),
 "jersey-central-power-light": dict(_FE, basis="issuer", moodys="A3, stable", sp="BBB+, stable", fitch="A-, stable"),
 "potomac-edison": dict(_FE, basis="senior secured", moodys="A3, stable", sp="A-, positive", fitch="A, stable"),
 "atmos-energy": dict(_ATO, basis="senior unsecured", moodys="A2, stable", sp="A-, stable", fitch=""),
 "atmos-pipeline-texas": dict(_ATO, moodys="A2, stable", sp="A-, stable", fitch=""),
 "duke-energy-carolinas": dict(_DUKE, moodys="Aa3, stable", sp="A, stable", fitch=""),
 "duke-energy-progress":  dict(_DUKE, moodys="Aa3, stable", sp="A, stable", fitch=""),
 "duke-energy-florida":   dict(_DUKE, moodys="A1, stable", sp="A, stable", fitch=""),
 "duke-energy-indiana":   dict(_DUKE, moodys="Aa3, stable", sp="A, stable", fitch=""),
 "consumers-energy": dict(moodys="A1, negative", sp="A, stable", fitch="A+, stable", basis="senior secured",
     asof="Mar 2026 (latest agency review)", src="CMS Energy Q1 2026 results presentation",
     url="https://s26.q4cdn.com/888045447/files/doc_financials/2026/q1/CMS-Energy-First-Quarter-2026-Results-Outlook.pdf"),
 "dominion-energy-virginia": dict(moodys="A3, stable", sp="BBB+, positive", fitch="A-, stable", basis="issuer",
     asof="Dec 21, 2026 (page read; no date given)", src="Dominion Energy investor relations, Virginia Power credit rating summary",
     url="https://investors.dominionenergy.com/fixed-income/vepco/default.aspx"),
 "niagara-mohawk": dict(moodys="Baa1, stable", sp="BBB+, stable", fitch="not rated", basis="long-term",
     asof="Nov 5, 2026", src="National Grid investor relations, credit ratings page",
     url="https://www.nationalgrid.com/investors/debt-investors/credit-ratings"),
 "commonwealth-edison": dict(_EXC, moodys="A1, stable", sp="A, stable", fitch=""),
 "peco-energy": dict(_EXC, moodys="A1, stable", sp="A, stable", fitch=""),
 "potomac-electric-power": dict(_EXC, moodys="A2, stable", sp="A, stable", fitch=""),
 "public-service-electric-gas": dict(moodys="A1", sp="A", fitch="", basis="senior secured",
     asof="Nov 2, 2026", src="PSEG investor relations, fixed income page",
     url="https://investor.pseg.com/financial-information/fixed-income/default.aspx"),
 "appalachian-power": dict(_AEP, moodys="Baa1, negative (N)", sp="BBB+, stable", fitch="A-, stable"),
 "ohio-power": dict(_AEP, moodys="Baa1, stable", sp="BBB+, stable", fitch="A-, stable"),
 "indiana-michigan-power": dict(_AEP, moodys="A2, stable", sp="BBB+, stable", fitch="A, stable"),
 "public-service-co-of-oklahoma": dict(_AEP, moodys="Baa1, stable", sp="BBB+, stable", fitch="A-, stable"),
 "southwestern-electric-power": dict(_AEP, moodys="Baa2, stable", sp="BBB+, stable", fitch="BBB+, stable"),
 "duke-energy-kentucky": dict(moodys="Baa1, negative", sp="BBB+, stable", fitch="", basis="senior unsecured", asof="Dec 2026 (page read; no date given)", src="Duke Energy investor relations, credit ratings page", url="https://duke-energy.com/investor-relations/credit-ratings"),
 "northern-states-power-minnesota": dict(_XEL, moodys="Aa3", sp="A", fitch="A+"),
 "public-service-co-of-colorado": dict(_XEL, moodys="A1", sp="A", fitch="A+"),
}
