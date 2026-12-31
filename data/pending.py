"""Pending rate cases (calendar). Money $M. 'due' = expected decision; 'due_note' says how sure.
Schedule fields (shown in the case notes box): events = list of dict(d="YYYY-MM-DD", what=..., src=..., url=...),
taken only from the commission's schedule, docket or release (company filing if that is all there is; say so in src).
Past dates drop off on the page by themselves. sched_note = what to say when no upcoming date is published.
sched_checked = the date the schedule was last checked (re-check weekly; hearings move)."""
CAL = [
 dict(state="MI", utility="DTE Electric", service="Electric", docket="n/s", due_basis="10-month legal deadline", filed="2026-04-28", notes="Filed two months after DTE won a $242.4M increase. The Attorney General says no more than $134.5M (about 2% for homes instead of 10%) and wants data center costs kept off other customers, including a separate rate class for very large loads.", req_rev=474.3, req_roe=None,
      due="2027-02-28", due_note="Estimate: Michigan's 10-month deadline from filing", src="Michigan AG press release, Aug 28, 2026",
      url="https://www.michigan.gov/ag/news/press-releases/2026/08/28/ag-nessel-seeks-to-slash-dtes-474-million-rate-hike-request-by-71"),
 dict(state="MI", utility="Consumers Energy", service="Electric", docket="U-22070", notes="Most of the ask is grid reliability spending ($248M), plus cost of capital ($103M), lost sales and O&M. Seeks 10.25% ROE (9.9% now) and a 44.65% equity share. Proposal for decision due Jan 21, 2027, order by Apr 2, 2027.", due_basis="10-month legal deadline", filed="2026-06-02", req_rev=481.0, req_roe=10.25,
      due="2027-04-02", due_note="Order expected by Apr 2, 2027 (company filing summary)", src="Consumers Energy investor summary of initial filing",
      url="https://s26.q4cdn.com/888045447/files/doc_downloads/2026/06/U-22070_Investor-Summary_Initial-Filing.pdf"),
  dict(state="IA", utility="MidAmerican Energy", service="Gas", docket="RPU-2026-0001", filed="2026-07-07", req_rev=None, req_roe=None,
      due_basis="10-month legal deadline", cur_note="no recent Iowa gas rate case in our sources",
      notes="Delivery-rate increase to fund gas line replacement and inspection, 24 miles of transmission pipeline integrity work and technology upgrades, plus higher labor and material costs. Typical home bill up about 5% ($2.89 a month); temporary rates took effect Jul 17, 2026, refundable with interest if final rates are lower.",
      due="2027-05-07", due_note="Estimate: Iowa's 10-month deadline from filing; interim rates in effect", src="Iowa Utilities Commission news release, Jul 8, 2026",
      url="https://iuc.iowa.gov/news/2026-07-08/midamerican-energy-files-proposed-rate-increase-iuc-four-consumer-comment-meetings-scheduled"),
 dict(state="MN", utility="Minnesota Power (ALLETE)", service="Electric", docket="E-015/GR-26-199", notes="Asks for 17.8% more revenue to run and upgrade its grid. Interim rates of about 15% (about $15 a month for a typical home) start Jan 1, 2027, largely offset by $120M+ of bill credits. The review covers affordability, keeping data center costs off existing customers, and executive pay.", due_basis="state timeline, from report", filed="2026-11-02", req_rev=134.4, req_roe=None,
      due="2027-12-31", due_note="Late 2027 expected; interim ~15% from Jan 1, 2027", src="Grand Rapids Herald-Review, Dec 2026",
      url="http://www.grandrapidsmn.com/news/interim-electric-rate-increase-approved-for-minnesota-power-customers/article_bda988bc-8f6b-4e45-ace2-e15cc64d55c5.html"),
 dict(state="MN", utility="Great Plains Natural Gas", service="Gas", docket="G-004/GR-26-335", cur_note="last case decided Oct 2020 (19-511); ROE not yet found", notes="Asks for about 12.7% more revenue. Interim rates of about 11.2% start Jan 1, 2027, refundable if final rates are lower. The case has gone to an administrative judge for hearings; a decision is expected in 2027.", due_basis="state timeline, from report", filed="2026-11-01", req_rev=4.5, req_roe=None,
      due="2027-10-31", due_note="2027 expected; interim 11.2% from Jan 1, 2027", src="KROX report of MN PUC action, Dec 4, 2026",
      url="https://kroxam.com/mn-public-utilities-commission-starts-review-of-great-plains-natural-gas-companys-rate-increase-request/"),
]

# ---- more pending cases (added Dec 22, 2026; dates from commission or company sources only) ----
CAL += [
 dict(state="MN", utility="Otter Tail Power", holding="Otter Tail Corporation", service="Electric", docket="E-017/GR-25-359", filed="2025-10-31", req_rev=44.8, req_roe=None,
      due_basis="commission schedule", due="2027-04-30", due_note="Expected: agenda meeting March 2027, final order due April 2027 (MN PUC rate case page)",
      notes="Asks for about $44.8M (17.7%) more in Minnesota retail electric rates. Interim rates of $28.6M (11.3%), less than the $33.1M asked, have applied since Jan 1, 2026 and are refundable with interest if final rates are lower.",
      src="MN PUC general rate case pages", url="https://mn.gov/puc/activities/financial-analysis/general-rate-case/otter-tail-electric"),
 dict(state="OR", utility="Portland General Electric", holding="Portland General Electric", service="Electric", docket="UE 473", filed="2026-08", req_rev=178.8, req_roe=None,
      due_basis="commission release", due="2027-06-30", due_note="Expected: final decision in June 2027; changes in effect by Jul 4, 2027 (Oregon PUC release)",
      notes="Asks for $178.8M, about 4.8% across all customers. The company says an average home using 780 kWh a month would pay $8.33 more (3.9%).",
      src="Oregon PUC news release on UE 473", url="https://www.oregon.gov/puc/news-events/Documents/PR-202628.pdf"),
 dict(state="OR", utility="Pacific Power (PacifiCorp)", holding="Berkshire Hathaway Energy", service="Electric", docket="UE 470", filed="2026-05", req_rev=170.7, req_roe=None,
      due_basis="10-month suspension", due="2027-03-31", due_note="Expected: final decision in March 2027 (Oregon PUC release)",
      notes="Asks for $170.7M (8.6%). The commission refused a 2.8% interim increase from Jun 4, 2026, saying PacifiCorp had not shown the need, and is reviewing the full case.",
      src="Oregon PUC news release on UE 470", url="https://www.oregon.gov/puc/news-events/Documents/PR-202611.pdf"),
 dict(state="CA", utility="Pacific Gas and Electric", holding="PG&E Corporation", service="Electric", docket="A.25-05-009", filed="2025-05-15", req_rev=1237.0, req_roe=None,
      due_basis="scoping memo", due="2027-05-31", due_note="Expected: new rates authorized in May 2027 (CPUC fact sheet and scoping memo)",
      cur_note="ROE is set in California's separate cost-of-capital case",
      notes="2027 general rate case covering electric and gas. Asks for $16.637B in 2027, $1.237B (8%) more than 2026, then about 6.1% a year for 2028-2030. A typical non-CARE home would pay about $10.64 a month more in 2027 (+3.6%, electric and gas combined).",
      src="CPUC fact sheet, PG&E 2027 GRC", url="https://www.cpuc.ca.gov/-/media/cpuc-website/proceedings-and-rulemaking/documents/pge-2027-gre-pph/fact-sheet-pge-2027-grc-a2505009---final.pdf"),
 dict(state="MN", utility="CenterPoint Energy Minnesota Gas", holding="CenterPoint Energy", service="Gas", docket="n/s", filed="2026-11", req_rev=114.6, req_roe=None,
      due_basis="state timeline, from report", due="2027-12-31", due_note="Expected late 2027 (commission, as reported)",
      notes="Multi-year request: about $114.6M for 2027, then $91.2M more in 2028 and $46.6M in 2029. The commission accepted the case and approved $92.6M of interim rates, refundable if final rates are lower.",
      src="KTTC report of MN PUC action, Dec 4, 2026", url="https://www.kttc.com/2026/12/04/centerpoint-energys-natural-gas-rate-increase-proposal-be-reviewed-after-mpuc-approval/"),
 dict(state="MO", utility="Ameren Missouri", holding="Ameren", service="Electric", docket="ER-2026-0291", filed="2026-06-26", req_rev=343.0, req_roe=None,
      due_basis="11-month legal deadline", due="2027-05-26", due_note="Estimate: Missouri's 11-month deadline from filing",
      notes="Asks for about $343M more a year in electric base rates, about $13 a month for an average home. Local public hearings run Jan 19–26, 2027.",
      src="MO PSC press releases PR-27-01 and PR-27-38", url="https://psc.mo.gov/Electric/PSC_Sets_Intervention_Deadline_for_Ameren_Missouri_General_Rate_Case_-_pr-27-01"),
 dict(state="MO", utility="Evergy Missouri West", holding="Evergy", service="Electric", docket="ER-2027-0077", filed="2026-11-03", req_rev=182.6, req_roe=None,
      due_basis="11-month legal deadline", due="2027-10-03", due_note="Estimate: Missouri's 11-month deadline from filing",
      notes="Asks for about $182.6M more a year; Evergy estimates about $17.25 a month more for an average home. Local public hearings are not scheduled yet.",
      src="MO PSC press release PR-27-35", url="https://psc.mo.gov/Electric/PSC_Sets_Intervention_Deadline_in_Evergy_Missouri_West_Rate_Case_-_pr-27-35"),
 dict(state="NY", utility="New York State Electric & Gas", holding="Avangrid", service="Electric", docket="25-E-0375", filed="2025-06-30", req_rev=464.4, req_roe=None,
      due_basis="no date published", due=None, due_note="No decision date published; temporary rates in place since May 2026",
      notes="Asks for about $464.4M more in electric revenue (35% on delivery); a 600 kWh home would pay $33.12 a month more (+23.7%). Hearings ran Feb 9–Mar 6, 2026. On May 14, 2026 the PSC set temporary rates: +$52.6M (3.7%), keeping the 9.2% ROE, until a final decision.",
      src="NY DPS temporary rate case summary, May 2026", url="https://dps.ny.gov/system/files/documents/2026/05/nyseg-electric-temporary-rate-case-summary_0.pdf"),
 dict(state="NY", utility="Rochester Gas and Electric", holding="Avangrid", service="Electric", docket="25-E-0379", filed="2025-06-30", req_rev=220.2, req_roe=None,
      due_basis="no date published", due=None, due_note="No decision date published; temporary rates in place since May 2026",
      notes="Asks for about $220.2M more in electric revenue (36% on delivery); a 600 kWh home would pay $33.01 a month more (+26%). Heard together with NYSEG; temporary rates set in May 2026 until a final decision.",
      src="NY DPS pending electric rate cases page", url="https://dps.ny.gov/pending-and-recent-electric-rate-cases"),
]
_H = {"UGI Electric": "UGI Corporation", "DTE Electric": "DTE Energy", "Consumers Energy": "CMS Energy", "MidAmerican Energy": "Berkshire Hathaway Energy",
      "Minnesota Power (ALLETE)": "ALLETE", "Great Plains Natural Gas": "MDU Resources"}
for _c in CAL:
    _c.setdefault("holding", _H.get(_c["utility"], ""))

# ---- schedules (checked Dec 22, 2026) ----
_S = {
 "R-2025-3059430": dict(
    events=[dict(d="2026-08-12", stage="hearings", what="Evidentiary hearings (Aug 12–13)", src="PA PUC docket", url="https://www.puc.pa.gov/docket/R-2025-3059430"), dict(d="2026-10-16", stage="rec", what="Judges' recommended decision issued", src="PA PUC docket", url="https://www.puc.pa.gov/docket/R-2025-3059430"), dict(d="2026-12-17", stage="order", what="PUC Opinion and Order issued", src="PA PUC docket", url="https://www.puc.pa.gov/docket/R-2025-3059430")],
    sched_note="The PUC issued its Opinion and Order on Dec 17, 2026 after a judge's recommended decision (Oct 16) and exceptions. We are adding the outcome to the decisions table once the order text is read."),
 "n/s|DTE Electric": dict(
    events=[],
    sched_note="No hearing schedule found on the Michigan PSC pages we can read. Michigan law requires an order within 10 months of filing, so about end of February 2027."),
 "U-22070": dict(
    events=[dict(d="2027-01-21", stage="rec", what="Administrative law judge's proposal for decision due", src="Consumers Energy filing summary", url="https://s26.q4cdn.com/888045447/files/doc_downloads/2026/06/U-22070_Investor-Summary_Initial-Filing.pdf"),
            dict(d="2027-04-02", stage="order", what="Commission order expected by this date", src="Consumers Energy filing summary", url="https://s26.q4cdn.com/888045447/files/doc_downloads/2026/06/U-22070_Investor-Summary_Initial-Filing.pdf")],
    sched_note="Dates are from the company's summary of the case schedule; the Michigan PSC docket was not readable from our tools."),
 "RPU-2026-0001": dict(
    events=[dict(d="2026-07-17", stage="interim", what="Temporary (interim) rates take effect", src="Iowa Utilities Commission release, Jul 8, 2026", url="https://iuc.iowa.gov/news/2026-07-08/midamerican-energy-files-proposed-rate-increase-iuc-four-consumer-comment-meetings-scheduled"),
            dict(d="2026-09-08", stage="comment", what="Consumer comment meeting, Cedar Rapids", src="Iowa Utilities Commission release, Jul 8, 2026", url="https://iuc.iowa.gov/news/2026-07-08/midamerican-energy-files-proposed-rate-increase-iuc-four-consumer-comment-meetings-scheduled"),
            dict(d="2026-09-09", stage="comment", what="Consumer comment meetings, virtual and Des Moines", src="Iowa Utilities Commission release, Jul 8, 2026", url="https://iuc.iowa.gov/news/2026-07-08/midamerican-energy-files-proposed-rate-increase-iuc-four-consumer-comment-meetings-scheduled"),
            dict(d="2026-09-10", stage="comment", what="Consumer comment meeting, Sioux City", src="Iowa Utilities Commission release, Jul 8, 2026", url="https://iuc.iowa.gov/news/2026-07-08/midamerican-energy-files-proposed-rate-increase-iuc-four-consumer-comment-meetings-scheduled")],
    sched_note="The commission said a hearing date would be set later; we have not found it published yet."),
 "E-015/GR-26-199": dict(
    events=[dict(d="2027-01-01", stage="interim", what="Interim rates of about 15% start", src="MN PUC release, Dec 11, 2026", url="https://content.govdelivery.com/accounts/MNPUBUC/bulletins/4360718")],
    sched_note="Public hearing and evidentiary hearing dates are not published yet; the commission expects to decide in late 2027."),
 "G-004/GR-26-335": dict(
    events=[dict(d="2027-01-01", stage="interim", what="Interim rates of about 11.2% start", src="KROX report of MN PUC action, Dec 4, 2026", url="https://kroxam.com/mn-public-utilities-commission-starts-review-of-great-plains-natural-gas-companys-rate-increase-request/")],
    sched_note="Hearing dates are not published yet; a decision is expected in 2027."),
 "E-017/GR-25-359": dict(events=[
    dict(d="2026-01-01", stage="interim", what="Interim rates of $28.6M (11.3%) start", src="MN PUC case page", url="https://mn.gov/puc/activities/financial-analysis/general-rate-case/otter-tail-electric"),
    dict(d="2026-08-03", stage="hearings", what="Evidentiary hearings (Aug 3–4)", src="MN PUC case page", url="https://mn.gov/puc/activities/financial-analysis/general-rate-case/otter-tail-electric"),
    dict(d="2026-08-10", stage="comment", what="Public comment period closes", src="MN PUC case page", url="https://mn.gov/puc/activities/financial-analysis/general-rate-case/otter-tail-electric"),
    dict(d="2026-11-09", stage="rec", what="Administrative law judge's report due", src="MN PUC case page", url="https://mn.gov/puc/activities/financial-analysis/general-rate-case/otter-tail-electric"),
    dict(d="2027-03-15", stage="order", est=True, what="Commission agenda meeting (March 2027, day not set)", src="MN PUC rate case list", url="https://mn.gov/puc/activities/financial-analysis/general-rate-case")]),
 "UE 473": dict(events=[
    dict(d="2026-11-10", stage="comment", what="Virtual public comment meeting", src="Oregon PUC release", url="https://www.oregon.gov/puc/news-events/Documents/PR-202628.pdf"),
    dict(d="2027-07-04", stage="rates", what="Approved changes take effect by this date", src="Oregon PUC release", url="https://www.oregon.gov/puc/news-events/Documents/PR-202628.pdf")],
    sched_note="Hearing dates are not in the commission's release; the final decision is expected in June 2027."),
 "UE 470": dict(events=[], sched_note="The commission's release gives no hearing dates; a final decision is expected in March 2027."),
 "A.25-05-009": dict(events=[
    dict(d="2025-10-22", stage="comment", what="Public participation hearings (Oct 22–23, Nov 7, 2025)", src="CPUC fact sheet", url="https://www.cpuc.ca.gov/-/media/cpuc-website/proceedings-and-rulemaking/documents/pge-2027-gre-pph/fact-sheet-pge-2027-grc-a2505009---final.pdf")],
    sched_note="The judge's proposed decision date is not published; the CPUC expects new rates to be authorized in May 2027."),
 "R-2026-3060855": dict(events=[], sched_note="The PUC's decision is due by Dec 26, 2026; hearing dates were announced separately and have passed."),
 "n/s|CenterPoint Energy Minnesota Gas": dict(events=[], sched_note="Hearing dates are not published yet; a final decision is expected in late 2027."),
 "ER-2026-0291": dict(events=[
    dict(d="2027-01-19", stage="comment", what="Local public hearing, Cape Girardeau (6 pm)", src="MO PSC release PR-27-38", url="https://psc.mo.gov/Electric/PSC_Sets_Local_Public_Hearing_Schedule_in_Ameren_Electric_Rate_Case_%E2%80%93_pr-27-38"),
    dict(d="2027-01-20", stage="comment", what="Local public hearings, St. Louis (noon) and St. Charles (6 pm)", src="MO PSC release PR-27-38", url="https://psc.mo.gov/Electric/PSC_Sets_Local_Public_Hearing_Schedule_in_Ameren_Electric_Rate_Case_%E2%80%93_pr-27-38"),
    dict(d="2027-01-21", stage="comment", what="Local public hearings, virtual (noon) and Jefferson City (6 pm)", src="MO PSC release PR-27-38", url="https://psc.mo.gov/Electric/PSC_Sets_Local_Public_Hearing_Schedule_in_Ameren_Electric_Rate_Case_%E2%80%93_pr-27-38"),
    dict(d="2027-01-25", stage="comment", what="Local public hearing, St. Louis (noon)", src="MO PSC release PR-27-38", url="https://psc.mo.gov/Electric/PSC_Sets_Local_Public_Hearing_Schedule_in_Ameren_Electric_Rate_Case_%E2%80%93_pr-27-38"),
    dict(d="2027-01-26", stage="comment", what="Local public hearing, virtual (6 pm)", src="MO PSC release PR-27-38", url="https://psc.mo.gov/Electric/PSC_Sets_Local_Public_Hearing_Schedule_in_Ameren_Electric_Rate_Case_%E2%80%93_pr-27-38")],
    sched_note="Evidentiary hearing dates are not in the commission's releases."),
 "ER-2027-0077": dict(events=[], sched_note="Local public hearings are not scheduled yet (MO PSC, Nov 2026)."),
 "25-E-0375": dict(events=[
    dict(d="2026-02-09", stage="hearings", what="Evidentiary hearings (Feb 9–Mar 6)", src="NY DPS summary", url="https://dps.ny.gov/system/files/documents/2026/05/nyseg-electric-temporary-rate-case-summary_0.pdf"),
    dict(d="2026-05-14", stage="interim", what="Temporary rates ordered (+$52.6M)", src="NY DPS summary", url="https://dps.ny.gov/system/files/documents/2026/05/nyseg-electric-temporary-rate-case-summary_0.pdf")],
    sched_note="The PSC has not published a date for its final decision."),
 "25-E-0379": dict(events=[], sched_note="The PSC has not published a date for its final decision."),
}
# Pending cases batch 1, collected Dec 22, 2026.
# Paste the CAL block after the CAL list and the _S block after the _S dict, both ABOVE the final "for _c in CAL" loop.
# filed / due are only given where a source states them; "Estimate" in due_note marks our arithmetic.
CAL += [
 dict(state="IN", utility="Duke Energy Indiana", holding="Duke Energy", service="Electric", docket="Cause 46507", filed="2026-11-30", req_rev=431.3, req_roe=10.2,
      due_basis="date requested in agreed schedule", due="2027-09-22", due_note="Final order requested by Sep 22, 2027 in the schedule agreed by the parties",
      notes="Four steps: $275.1M around October 2027, then $71.1M, $42.6M and $42.5M each April to 2030, about 11% in all. Homes would pay about 13% more over the period. The money is for coal plants and grid upgrades; the governor has publicly opposed the request.",
      src="Duke Energy Indiana verified petition, Nov 30, 2026", url="https://indianacapitalchronicle.com/wp-content/uploads/2026/11/NEW-CAUSE_DEI_Verified-Petition_113026.pdf"),
 dict(state="OH", utility="Ohio Edison / Cleveland Electric Illuminating / Toledo Edison", holding="FirstEnergy", service="Electric", docket="26-0347-EL-AIR", filed="2026-05-22", req_rev=254.0, req_roe=10.2,
      due_basis="360 days once filing is complete", due=None, due_note="No date published; proposed rates would start Jul 1, 2027",
      notes="Ohio's first three-year plan for these utilities: $254.0M in year one, then $58.8M and $79.5M, with about 53% equity. A 1,000 kWh home would pay roughly $13 to $16 more a month by year three, depending on the utility. Comes months after rates set in November 2025.",
      src="PUCO bulletin on public hearings", url="https://content.govdelivery.com/accounts/OHPUC/bulletins/431ec3b"),
 dict(state="MD", utility="Baltimore Gas and Electric (electric)", holding="Exelon", service="Electric", docket="Case 9888", filed="2026-07-02", req_rev=156.1, req_roe=10.4,
      due_basis="180-day suspension", due="2027-01-28", due_note="Estimate: end of the initial 180-day suspension from Aug 1, 2026; the consumer advocate expects an order in early 2027",
      notes="About $8 more a month for the average home. The Office of People's Counsel wants rates cut by $43.9M instead, with a 7.3% ROE. BGE's current ROE is 9.5%.",
      positions=[("Office of People's Counsel", 7.3)],
      src="Maryland PSC Order No. 92503 (second errata)", url="https://psc.maryland.gov/wp-content/uploads/2026/07/Second_Errata-to-Order-No.-92503-9888.pdf"),
 dict(state="WA", utility="Puget Sound Energy", holding="Puget Energy", service="Electric", docket="UE-260005", filed="2026-02-27", req_rev=625.0, req_roe=None,
      due_basis="11-month review", due="2027-01-27", due_note="Estimate: Washington's 11-month review from filing; new rates proposed for February 2027",
      notes="Three-year plan: $625M in 2027 (15.2%), $179M in 2028 and $432M in 2029. An 800 kWh home would pay about $28 more a month in the first year. PSE says it funds over $3.2 billion of projects. Requested ROE is not in the documents we could read.",
      src="PSE customer notice, May 2026", url="https://www.pse.com/-/media/Project/PSE/Portal/Rate-documents/News-and-Filings/8752_PublicCommentHearingNoticeOnGRC_0526_Web.pdf"),
 dict(state="WA", utility="Puget Sound Energy", holding="Puget Energy", service="Gas", docket="UG-260006", filed="2026-02-27", req_rev=192.0, req_roe=None,
      due_basis="11-month review", due="2027-01-27", due_note="Estimate: Washington's 11-month review from filing; new rates proposed for February 2027",
      notes="Heard together with PSE's electric case. Three-year plan: $192M in 2027 (14.2%), $48.8M in 2028 and $57.8M in 2029. A 64-therm home would pay about $14 more a month in the first year.",
      src="PSE customer notice, May 2026", url="https://www.pse.com/-/media/Project/PSE/Portal/Rate-documents/News-and-Filings/8752_PublicCommentHearingNoticeOnGRC_0526_Web.pdf"),
 dict(state="WA", utility="Cascade Natural Gas", holding="MDU Resources", service="Gas", docket="UG-260127", filed="2026-05-29", req_rev=25.1, req_roe=None, cur_note="not stated in the last decision we hold",
      due_basis="proposed rate date", due="2027-05-01", due_note="Estimate: rates proposed for May 1, 2027, so an order is needed by then",
      notes="Two-year plan: $25.1M in May 2027 (13.9%) and $18.1M in May 2028 (8.8%). A 50-therm home would pay about $5.80 more a month in the first year. The commission is holding its January hearing date for a possible settlement.",
      src="Cascade cover letter to the UTC, May 29, 2026", url="https://www.cngc.com/wp-content/uploads/PDFs/Rates-Tariffs/Pending-Tariff-Changes/2026/260127-CNGC-GRC-Advice-W26-05-01-CLtr-5-29-26.pdf"),
 dict(state="AZ", utility="Southwest Gas (Arizona)", holding="Southwest Gas Holdings", service="Gas", docket="G-01551A-26-0018", filed="2026-02-27", req_rev=101.0, req_roe=10.25,
      due_basis="company's proposed schedule", due="2027-03-17", due_note="Estimate: open meeting date in the company's proposed schedule; the commission has set no vote date",
      notes="A 10.4% rise, about $5.18 a month for the average home, at 50.08% equity. The company first asked for yearly formula adjustments, then offered to drop them in December in return for keeping its existing billing adjustment. Last raised in 2025.",
      src="Southwest Gas public notice, Arizona docket", url="https://www.swgas.com/1409225713950/NOT-26-0018-SWG-Public-Notice.pdf"),
 dict(state="DE", utility="Delmarva Power (Delaware)", holding="Exelon", service="Electric", docket="25-1555", filed="2025-12-09", req_rev=75.83, req_roe=10.5, cur_note="last Delaware electric decision not yet in our database",
      due_basis="no date published", due=None, due_note="No decision date published; interim rates in effect, refundable",
      notes="First filed at $67.8M, raised to $75.8M in August 2026 (24.25% on distribution). An 834 kWh home would pay about $11.63 more a month. Interim rates now collect 75% of the June request, refundable with interest.",
      src="Delaware PSC public comment notice, Sep 2026", url="https://depsc.delaware.gov/wp-content/uploads/sites/54/2026/09/25-1555-Delmarva-Power-Electric-Rate-Case-Notice-for-Public-Comment-Session-no.-2.pdf"),
 dict(state="VA", utility="Virginia Natural Gas", holding="Southern Company Gas", service="Gas", docket="n/s", filed="2026-08-04", req_rev=None, req_roe=None, due_basis="no date published", due=None, due_note="No decision date published; interim rates from Jan 1, 2027, refundable",
      notes="Filed eight months after its last increase was approved, to recover about $66M of system investment. Average home would pay about $10 more a month. The dollar increase is not in the company's public summary.",
      src="Virginia Natural Gas news release, Aug 4, 2026 (company)", url="https://www.virginianaturalgas.com/news/press-releases/virginia-natural-gas-files-rate-request-to-support-continued-investment-in-safe-reliable-and-resilient-energy-delivery.html"),
 dict(state="VA", utility="Columbia Gas of Virginia", holding="NiSource", service="Gas", docket="PUR-2026-00014", filed="2026-05-07", req_rev=64.3, req_roe=None,
      due_basis="no date published", due=None, due_note="No decision date published; interim rates since Oct 12, 2026, refundable",
      notes="Two steps: $64.3M from October 2026 and $14.6M a year later. The average home bill would go from $97.28 to $111.12. The first step is already being charged and would be refunded with interest if the commission approves less.",
      src="Cardinal News, Jun 30, 2026", url="https://cardinalnews.org/2026/06/30/cardinal-commerce-notes-share-your-thoughts-on-columbia-gas-rate-increase-request/"),
 dict(state="CT", utility="Connecticut Light & Power (Eversource)", holding="Eversource Energy", service="Electric", docket="26-05-10", filed="2026-07-14", req_rev=727.0, req_roe=None, cur_note="last reviewed in 2018, before our database starts",
      due_basis="commission timetable, from report", due="2027-06-30", due_note="Final decision expected by the end of June 2027",
      notes="First full review since 2018. The Attorney General puts the request at $727M a year; later reports say $757M including storm costs. The average home would pay about $33 more a month (18% on delivery). New rates are proposed for Jul 1, 2027.",
      src="Connecticut Attorney General statement, Jul 14, 2026", url="https://portal.ct.gov/ag/press-releases/2026-press-releases/attorney-general-tong-statement-regarding-eversource-rate-hike-filing"),
 dict(state="NM", utility="El Paso Electric (New Mexico)", holding="Infrastructure Investments Fund", service="Electric", docket="25-00082-UT", filed="2026-03-27", req_rev=70.5, req_roe=10.7, cur_note="last New Mexico decision not yet in our database",
      due_basis="no date published", due=None, due_note="No decision date published; company asked for rates from Jan 1, 2027",
      notes="Two steps in 2027: an average 26.8% in January and a further 18.7% in October. Asks for 55.5% equity to pay for $408M of New Mexico investment. The application was amended in August and heard in December.",
      src="New Mexico PRC case page", url="https://www.prc.nm.gov/?p=33054"),
 dict(state="OK", utility="Oklahoma Gas and Electric", holding="OGE Energy", service="Electric", docket="n/s", filed="2026-09-30", req_rev=395.0, req_roe=None,
      due_basis="no date published", due=None, due_note="No decision date published; the company says new rates would likely start about six months after filing",
      notes="About $23.88 more a month for the average home (17.5%), to strengthen the grid. Its previous request, $332.5M, was cut to $126.7M in 2025.",
      src="GCN, Oct 7, 2026", url="https://gcn.com/seeks-395-million-rate-hike-first/22232/"),
 dict(state="NJ", utility="New Jersey Natural Gas", holding="New Jersey Resources", service="Gas", docket="GR26060278", filed="2026-06-01", req_rev=158.33, req_roe=10.1,
      due_basis="end of rate suspension", due="2027-03-01", due_note="Rates are suspended until Mar 1, 2027 unless the board decides earlier or extends again",
      notes="Filed at $157.6M and updated to $158.3M in September. New Jersey gas cases usually settle; the state's recent settlements set the ROE at 9.5% to 9.6%.",
      src="NJ BPU second suspension order, Oct 14, 2026", url="https://www.nj.gov/bpu/pdf/boardorders/2026/20261014/IIA%20ORDER%20NJNG%20Base%20Rate%20Case%202nd%20Suspension.pdf"),
 dict(state="SD", utility="MidAmerican Energy (South Dakota gas)", holding="Berkshire Hathaway Energy", service="Gas", docket="NG26-006", filed="2026-08-19", req_rev=8.9, req_roe=10.5, cur_note="South Dakota settlements usually keep the ROE confidential",
      due_basis="no date published", due=None, due_note="No decision date published; company asked for rates from Feb 1, 2027, which the commission has suspended",
      notes="Covers about 115,000 South Dakota gas customers. The commission suspended the proposed rates in September and is hiring consultants to review the filing.",
      src="South Dakota PUC docket NG26-006", url="https://puc.sd.gov/Dockets/NaturalGas/2026/NG26-006.aspx"),
 dict(state="NH", utility="Liberty Utilities (EnergyNorth Natural Gas)", holding="Algonquin Power & Utilities", service="Gas", docket="DG 26-037", filed="2026-07-30", req_rev=35.81, req_roe=None, cur_roe=9.3,
      due_basis="date requested by company", due="2027-08-01", due_note="Company asked for an order by Aug 1, 2027; tariffs are suspended to Sep 1, 2027",
      notes="Would raise the average home heating bill by about 16.5% in total. The company also asked for temporary rates of about $10.9M from November 2026. The current 9.3% ROE comes from its last settlement.",
      src="New Hampshire PUC Order No. 28,244", url="https://new-hampshire.libertyutilities.com/uploads/26-037-2026-08-17-nhpuc-order-28244.pdf"),
 dict(state="CO", utility="Black Hills Colorado Electric", holding="Black Hills Corp.", service="Electric", docket="26AL-0232E", filed="2026-06-12", req_rev=26.7, req_roe=10.5, cur_note="not stated in the 2025 decision we hold",
      due_basis="commission timetable, from report", due="2027-03-15", due_note="Estimate: decision expected in mid-March 2027",
      notes="Homes would pay about 14.7% more, or about 8.8% after refunds from two clean-energy accounts. Asks for 51.02% equity. Its last increase was approved in March 2025.",
      src="GCN, 2026", url="https://gcn.com/black-hills-corp-seeks-million-rate/20399/"),
 dict(state="MI", utility="Consumers Energy", holding="CMS Energy", service="Gas", docket="n/s", filed="2026-12-18", req_rev=216.0, req_roe=None,
      due_basis="10-month legal deadline", due="2027-10-18", due_note="Estimate: Michigan's 10-month deadline from filing",
      notes="Filed two months after a $139M gas increase was approved. Homes would pay about 8.5% more. The Attorney General has criticized the timing.",
      src="Michigan AG press release, Dec 18, 2026", url="https://www.michigan.gov/ag/news/press-releases/2026/12/18/consumers-energy-files-yet-another-natural-gas-rate-hike-request"),
]
def _e(d, stage, what, src, url, est=False):
    r = dict(d=d, stage=stage, what=what, src=src, url=url)
    if est: r["est"] = True
    return r
_pet = ("Agreed schedule in Duke's petition", "https://indianacapitalchronicle.com/wp-content/uploads/2026/11/NEW-CAUSE_DEI_Verified-Petition_113026.pdf")
_puco = ("PUCO bulletin", "https://content.govdelivery.com/accounts/OHPUC/bulletins/431ec3b")
_pse = ("Washington UTC case page", "https://www.utc.wa.gov/puget-sound-energy-grc-ue-260005-and-ug-260006-consolidated-0")
_pse_n = ("PSE customer notice", "https://www.pse.com/-/media/Project/PSE/Portal/Rate-documents/News-and-Filings/8752_PublicCommentHearingNoticeOnGRC_0526_Web.pdf")
_cng = ("Washington UTC case page", "https://www.utc.wa.gov/cascade-natural-gas-grc-ug-260127")
_swg = ("Southwest Gas public notice", "https://www.swgas.com/1409225713950/NOT-26-0018-SWG-Public-Notice.pdf")
_del = ("Delaware PSC Order 11037", "https://depsc.delaware.gov/wp-content/uploads/sites/54/2026/08/Regular-Item-1a-Docket-25-1555-Order-11037-08-05-2026-2.pdf")
_ct = ("NBC Connecticut", "https://www.nbcconnecticut.com/news/local/eversource-rate-hike-heres-how-connecticut-customers-can-weigh-in-on-the-proposed-increase/3803810/")
_nh = ("NH PUC Order No. 28,244", "https://new-hampshire.libertyutilities.com/uploads/26-037-2026-08-17-nhpuc-order-28244.pdf")
_psev = [_e("2026-09-29", "comment", "Public comment hearing, Lacey", *_pse), _e("2026-10-07", "comment", "Public comment hearing, virtual", *_pse),
         _e("2026-11-03", "hearings", "Evidentiary hearing (Nov 3–5)", *_pse), _e("2027-01-27", "order", "Decision due (11 months from filing)", *_pse_n, est=True),
         _e("2027-02-01", "rates", "New rates proposed to start (February 2027)", *_pse_n, est=True)]
_S.update({
 "Cause 46507": dict(events=[_e("2027-03-09", "comment", "Consumer advocate and intervenors file testimony", *_pet), _e("2027-04-26", "hearings", "Evidentiary hearing (Apr 26–May 7)", *_pet),
     _e("2027-09-22", "order", "Final order requested by this date", *_pet)], sched_note="Dates are from the schedule agreed by the parties; the commission can change them."),
 "26-0347-EL-AIR": dict(events=[_e("2026-12-02", "comment", "Public hearing, Cleveland", *_puco), _e("2026-12-09", "comment", "Public hearing, Akron", *_puco), _e("2026-12-17", "comment", "Public hearing, Toledo", *_puco),
     _e("2027-03-01", "hearings", "Evidentiary hearing starts, Columbus", *_puco)], sched_note="The commission has not published a decision date."),
 "Case 9888": dict(events=[_e("2026-11-06", "hearings", "Evidentiary hearings begin", "Maryland Office of People's Counsel", "https://content.govdelivery.com/accounts/MDOPC/bulletins/42c56f5"),
     _e("2027-01-28", "order", "Initial 180-day suspension ends", "Maryland PSC Order No. 92503", "https://psc.maryland.gov/wp-content/uploads/2026/07/Second_Errata-to-Order-No.-92503-9888.pdf", est=True)],
     sched_note="The commission can extend the suspension, so the order could come later."),
 "UE-260005": dict(events=list(_psev), sched_note="Heard together with the gas case, UG-260006."),
 "UG-260006": dict(events=list(_psev), sched_note="Heard together with the electric case, UE-260005."),
 "UG-260127": dict(events=[_e("2027-01-26", "hearings", "Hearing, Lacey and online (held for a possible settlement)", *_cng),
     _e("2027-05-01", "rates", "New rates proposed to start", "Cascade cover letter", "https://www.cngc.com/wp-content/uploads/PDFs/Rates-Tariffs/Pending-Tariff-Changes/2026/260127-CNGC-GRC-Advice-W26-05-01-CLtr-5-29-26.pdf", est=True)],
     sched_note="The schedule was revised twice in October 2026."),
 "G-01551A-26-0018": dict(events=[_e("2026-10-22", "comment", "Telephone comment meetings (Oct 22–28, Nov 3)", *_swg), _e("2026-12-07", "hearings", "Evidentiary hearing (Dec 7–14)", *_swg),
     _e("2027-03-17", "order", "Commission vote, on the company's proposed schedule", "Southwest Gas application", "https://swgas.com/1409225516460/2026-AZ-General-Rate-Case.pdf", est=True)],
     sched_note="The commission has not set a vote date; new rates are expected in spring 2027."),
 "25-1555": dict(events=[_e("2026-07-09", "interim", "Interim rates of $34.3M start", *_del), _e("2026-09-23", "comment", "Public comment session, Dover", "Delaware PSC notice", "https://depsc.delaware.gov/wp-content/uploads/sites/54/2026/09/25-1555-Delmarva-Power-Electric-Rate-Case-Notice-for-Public-Comment-Session-no.-2.pdf"),
     _e("2026-12-09", "interim", "Interim rates rise to $51.5M", *_del)], sched_note="Evidentiary hearings will be announced in a further public notice."),
 "n/s|Virginia Natural Gas": dict(events=[_e("2027-01-01", "interim", "Interim rates start, refundable", "Company news release", "https://www.virginianaturalgas.com/news/press-releases/virginia-natural-gas-files-rate-request-to-support-continued-investment-in-safe-reliable-and-resilient-energy-delivery.html")],
     sched_note="No hearing dates found yet."),
 "PUR-2026-00014": dict(events=[_e("2026-10-12", "interim", "First step charged as interim rates", "Cardinal News, Sep 25, 2026", "https://cardinalnews.org/2026/09/25/as-temperatures-dip-columbia-gas-rates-set-to-rise/"),
     _e("2026-12-15", "hearings", "Public hearing, Richmond", "Cardinal News, Sep 25, 2026", "https://cardinalnews.org/2026/09/25/as-temperatures-dip-columbia-gas-rates-set-to-rise/")], sched_note="The commission has not published a decision date."),
 "26-05-10": dict(events=[_e("2026-12-09", "comment", "Final public hearing, online", *_ct), _e("2027-01-27", "comment", "Written comments close", *_ct),
     _e("2027-06-30", "order", "Final decision expected by this date", *_ct, est=True), _e("2027-07-01", "rates", "New rates proposed to start", *_ct, est=True)], sched_note="Dates are from a news report of the regulator's timetable."),
 "25-00082-UT": dict(events=[_e("2026-12-09", "hearings", "Evidentiary hearing (Dec 9–22), online", "New Mexico PRC case page", "https://www.prc.nm.gov/?p=33054")], sched_note="The commission has not published a decision date."),
 "n/s|Oklahoma Gas and Electric": dict(events=[], sched_note="No hearing schedule found yet."),
 "GR26060278": dict(events=[_e("2027-03-01", "order", "Current rate suspension ends", "NJ BPU suspension order", "https://www.nj.gov/bpu/pdf/boardorders/2026/20261014/IIA%20ORDER%20NJNG%20Base%20Rate%20Case%202nd%20Suspension.pdf", est=True)],
     sched_note="The case is before an administrative law judge."),
 "NG26-006": dict(events=[], sched_note="No hearing date published on the docket."),
 "DG 26-037": dict(events=[_e("2026-10-06", "hearings", "Hearing on temporary rates", *_nh), _e("2027-08-01", "order", "Order requested by the company", *_nh, est=True),
     _e("2027-09-01", "rates", "Tariff suspension ends", *_nh, est=True)], sched_note="Final hearing dates are not yet set."),
 "26AL-0232E": dict(events=[_e("2027-03-15", "order", "Decision expected (mid-March)", "GCN report", "https://gcn.com/black-hills-corp-seeks-million-rate/20399/", est=True)], sched_note="Timing is from a news report; hearing dates not found."),
 "n/s|Consumers Energy": dict(events=[_e("2027-10-18", "order", "10-month legal deadline", "Michigan AG press release", "https://www.michigan.gov/ag/news/press-releases/2026/12/18/consumers-energy-files-yet-another-natural-gas-rate-hike-request", est=True)], sched_note="Newly filed; no schedule yet."),
})

# Pending cases batch 2, collected Dec 22, 2026. Same placement as pending-01.
CAL += [
 dict(state="OH", utility="Duke Energy Ohio", holding="Duke Energy", service="Electric", docket="26-0132-EL-AIR", filed="2026-03", req_rev=90.2, req_roe=None,
      due_basis="no date published", due=None, due_note="No decision date published; settled rates would start in mid-2027 if approved",
      notes="A December settlement would add $6.16 a month for a typical home, down from the $8.32 first asked. Staff had supported 5.93% to 7.35% more distribution revenue. The commission still has to approve it. A separate gas case is also pending.",
      src="Ohio Consumers' Counsel fact sheet", url="https://occ.ohio.gov/factsheet/duke-energy-ohio-rate-increase-26-0132-el-air"),
]
_oc = ("Ohio Consumers' Counsel", "https://occ.ohio.gov/factsheet/duke-energy-ohio-rate-increase-26-0132-el-air")
_S.update({
 "26-0132-EL-AIR": dict(events=[
    dict(d="2026-12-01", stage="comment", what="Public hearing, Middletown", src=_oc[0], url=_oc[1]),
    dict(d="2026-12-10", stage="comment", what="Public hearings, Cincinnati and Hamilton", src=_oc[0], url=_oc[1]),
    dict(d="2027-01-20", stage="hearings", what="Evidentiary hearing on the settlement, Columbus", src="Fox19 report, Dec 18, 2026", url="https://www.fox19.com/2026/12/18/duke-energy-reduces-proposed-rate-hike-ohio-governor-rips-13-proposed-increase-hoosiers/")],
    sched_note="The $90.2M figure, the January hearing date and the settlement terms are from local news reports."),
})

# Pending cases batch 3, collected Dec 22, 2026. Same placement as pending-01.
_nd52 = ("North Dakota PSC scheduling order, Dec 2026", "https://www.psc.nd.gov/webdocs/case/26-0052/026-010.pdf")
_xq = ("Xcel Energy third-quarter 2026 earnings report", "https://www.sec.gov/Archives/edgar/data/72903/000007290326000178/xcelearningsreleaseq32026.htm")
_aq = ("AEP 10-Q, second quarter 2026", "https://www.sec.gov/Archives/edgar/data/4904/000000490426000059/R57.htm")
_ap = ("Cardinal News, Oct 1, 2026", "https://cardinalnews.org/2026/10/01/regulators-prepare-to-hear-appalachian-powers-case-for-raising-rates/")
_od = ("Cardinal News, Oct 16, 2026", "https://cardinalnews.org/2026/10/16/old-dominion-power-rate-increase-request-heads-to-state-regulators/")
_nd = ("Xcel Energy application, ND PSC", "https://www.psc.nd.gov/webdocs/case/26-0052/001-010.pdf")
CAL += [
 dict(state="VA", utility="Appalachian Power", holding="American Electric Power", service="Electric", docket="PUR-2026-00044", filed="2026-05", req_rev=61.4, req_roe=10.5,
      due_basis="legal deadline", due="2027-01-15", due_note="Final order due by Jan 15, 2027, per news report",
      notes="Homes would pay about $9.10 more a month. Commission staff want base revenue cut by $5.5M instead, with a 9.65% ROE; the Attorney General's witness proposed 9.325%. New rates would start no earlier than March 2027.",
      positions=[("Commission staff", 9.65), ("Attorney General", 9.325)], src=_ap[0], url=_ap[1]),
 dict(state="VA", utility="Kentucky Utilities (Old Dominion Power)", holding="PPL", service="Electric", docket="PUR-2026-00051", filed="2026-04", req_rev=19.0, req_roe=10.95,
      due_basis="no date published", due=None, due_note="No decision date found; company wants new rates from Feb 1, 2027",
      notes="A 22.4% rise: about $36.66 more a month for a 1,000 kWh home. Commission staff support $11.9M and a 9.8% ROE, or about $23 a month.",
      positions=[("Commission staff", 9.8)], src=_od[0], url=_od[1]),
 dict(state="NM", utility="Southwestern Public Service (New Mexico)", holding="Xcel Energy", service="Electric", docket="n/s", filed="2025-11", req_rev=168.0, req_roe=10.5,
      due_basis="company estimate", due=None, due_note="Decision was expected by the end of 2026; none found yet",
      notes="A June 2026 settlement would allow $90M (7.7%), a 9.5% ROE and 54.7% equity. Commission staff oppose parts of it. The hearing examiners recommended approval in October with minor changes.",
      src=_xq[0], url=_xq[1]),
 dict(state="TX", utility="Southwestern Electric Power (Texas)", holding="American Electric Power", service="Electric", docket="PUCT 58819", filed="2025-10-14", req_rev=95.0, req_roe=10.75,
      due_basis="no date published", due=None, due_note="Proposed order published Dec 21, 2026; the commission's vote is still to come",
      notes="A settlement with staff and all intervenors would allow $47.5M net and a 9.53% ROE, raising a 1,000 kWh home's bill 7.7% to about $145.72 a month, plus a surcharge back to March 2026.",
      positions=[("Commission staff", 9.6)], src="Energy and Policy Institute report on the settlement", url="https://energyandpolicy.org/aep-swepco-customer-bills/"),
 dict(state="TX", utility="Electric Transmission Texas", holding="AEP / Berkshire Hathaway Energy", service="Electric", docket="PUCT 59642", filed="2026-04-20", req_rev=42.1, req_roe=10.5,
      due_basis="no date published", due=None, due_note="No decision date published; interim rates since Aug 1, 2026, refundable",
      notes="A transmission-only company. The parties signed an amended settlement on Aug 28, 2026: yearly revenue of $404.8M against $439.3M asked, a 9.60% ROE and 41% equity. The commission has not yet signed a final order. It asked for 45% equity.",
      src="PUCT Docket 59642, revised proposed order (item 100)", url="https://interchange.puc.texas.gov/search/documents/?controlNumber=59642&itemNumber=100"),
 dict(state="ND", utility="Northern States Power (North Dakota gas)", holding="Xcel Energy", service="Gas", docket="PU-26-52", filed="2026-01-30", req_rev=13.761, req_roe=10.85, cur_note="9.9% was approved in 2024, per the application",
      due_basis="no date published", due=None, due_note="No decision date set; the scheduling order sets testimony dates through Apr 30, 2027",
      notes="An 11.9% rise at 52.5% equity on a $235M rate base. Interim rates of about $12M have been charged since April 1, 2026.",
      src=_nd[0], url=_nd[1]),
]
_S.update({
 "PUR-2026-00044": dict(events=[_e("2026-10-19", "comment", "Public comment hearing", *_ap), _e("2026-10-20", "hearings", "Evidentiary hearing", *_ap), _e("2027-01-15", "order", "Final order due", *_ap), _e("2027-03-01", "rates", "Earliest start for new rates", *_ap)], sched_note="Dates are from a news report."),
 "PUR-2026-00051": dict(events=[_e("2026-11-12", "hearings", "Public hearing", *_od), _e("2027-02-01", "rates", "New rates proposed to start", *_od, est=True)], sched_note="The commission has not published a decision date."),
 "n/s|Southwestern Public Service (New Mexico)": dict(events=[_e("2026-10-23", "rec", "Hearing examiners recommended approving the settlement", *_xq)], sched_note="The last update we could read was from early November 2026."),
 "PUCT 58819": dict(events=[], sched_note="The settlement is awaiting a commission vote."),
 "PUCT 59642": dict(events=[_e("2026-08-01", "interim", "Interim rates start, refundable", *_aq)], sched_note="The hearing schedule was suspended in July 2026 because of the settlement."),
 "PU-26-52": dict(events=[_e("2026-04-01", "interim", "Interim rates start, refundable", *_xq),
    _e("2027-02-05", "comment", "PSC staff testimony due", *_nd52), _e("2027-03-26", "comment", "Company rebuttal testimony due", *_nd52),
    _e("2027-04-12", "comment", "Staff reply testimony due", *_nd52), _e("2027-04-30", "comment", "Company reply testimony due", *_nd52)],
    sched_note="The scheduling order sets testimony dates through Apr 30, 2027; no hearing or decision date is set yet.", sched_checked="2026-12-24"),
})

# Pending cases batch 4, collected Dec 22, 2026. Same placement as pending-01.
_rw = ("Rocky Mountain Power application, May 12, 2026", "https://wyofile.com/wp-content/uploads/RMP-rate-hike-request-to-WyPSC-May-2026.pdf")
CAL += [
 dict(state="WY", utility="Rocky Mountain Power (Wyoming)", holding="PacifiCorp (Berkshire Hathaway Energy)", service="Electric", docket="n/s", filed="2026-05-12", req_rev=70.5, req_roe=9.7,
      due_basis="no date published", due=None, due_note="No decision date found; company wants new rates from Mar 15, 2027",
      notes="An 8.8% rise overall: $68.3M from Mar 15, 2027 and a net $2.2M from Apr 1, 2027. The company asks for a 50% equity share and a 7.56% overall return. Its ROE today is 9.5%.",
      src=_rw[0], url=_rw[1]),
]
_S.update({
 "n/s|Rocky Mountain Power (Wyoming)": dict(events=[_e("2027-03-15", "rates", "Company's requested start for new rates", *_rw, est=True)],
      sched_note="Hearing dates not found yet."),
})

# Pending cases batch 5, collected Dec 22, 2026. Same placement as pending-01.
_ea = ("Entergy Arkansas rate case page", "https://www.entergyarkansas.com/ratecase2026")
_eb = ("Entergy filing summary, Oct 2026", "https://s201.q4cdn.com/714390239/files/doc_downloads/2026/10/v2/E-AR-base-rate-case-filing.pdf")
_sp = ("Spire 8-K, Nov 2, 2026", "https://www.sec.gov/Archives/edgar/data/0001126956/000119312526443825/sr-20261102.htm")
_se = ("Sempra 8-K, Jun 15, 2026", "https://www.sec.gov/Archives/edgar/data/0001032208/000103220826000037/sempra-20260615.htm")
_sd = ("SDG&E rate case page", "https://sdge.com/GRC")
_mi = ("Citizens Utility Board update, Dec 3, 2026", "https://www.citizensutilityboard.org/blog/2026/12/03/update-on-rate-hike-battles-before-the-illinois-commerce-commission-icc/")
_mf = "Filed Mar 20, 2026. The Citizens Utility Board argues for a 9.45%% ROE and a cut of about %s."
CAL += [
 dict(state="AR", utility="Entergy Arkansas", holding="Entergy", service="Electric", docket="26-001-U", filed="2026-02-27", req_rev=44.6, req_roe=9.7,
      due_basis="company target", due="2026-12-31", due_note="Company expected a decision in Dec 2026; none found by Dec 22, 2026",
      notes="First full rate case in ten years. It would also fold the yearly formula rate plan charges into base rates. The company shows almost no change for homes overall and about 7% more for small businesses.", src=_ea[0], url=_ea[1]),
 dict(state="CA", utility="San Diego Gas & Electric", holding="Sempra", service="Electric", docket="A.26-06-015", filed="2026-06-15", req_rev=280.0, req_roe=None,
      due_basis="company request", due="2027-12-31", due_note="Company asked for a proposed decision by the end of 2027", cur_note="ROE is set in California's separate cost-of-capital case",
      notes="2028 general rate case covering electric and gas. Asks for about $3.8B in 2028, $280M (8.1%) more than its 2027 estimate. A typical home would pay about $14.03 more a month for electricity and $8.45 more for gas.", src=_sd[0], url=_sd[1]),
 dict(state="CA", utility="Southern California Gas", holding="Sempra", service="Gas", docket="A.26-06-014", filed="2026-06-15", req_rev=None, req_roe=None,
      due_basis="company request", due="2027-12-31", due_note="Company asked for a proposed decision by the end of 2027", cur_note="ROE is set in California's separate cost-of-capital case",
      notes="2028 general rate case. Asks for a $5.096B revenue requirement in 2028, then 6.2%, 5.8% and 5.5% more in the next three years. An average home would pay about $5.67 more a month in 2028.", src=_se[0], url=_se[1]),
 dict(state="MO", utility="Spire Missouri", holding="Spire Inc.", service="Gas", docket="GR-2027-0075", filed="2026-11-02", req_rev=228.0, req_roe=10.5,
      due_basis="11-month legal deadline", due="2027-10-02", due_note="Estimate: Missouri's 11-month deadline from filing",
      notes="Of the $228M, $57M would already be collected through a pipe replacement charge, so $171M is new. The company asks for a 55% equity share and a $5.1B rate base.", src=_sp[0], url=_sp[1]),
 dict(state="IL", utility="MidAmerican Energy (Illinois)", holding="Berkshire Hathaway Energy", service="Electric", docket="26-0331", filed="2026-03-20", req_rev=26.1, req_roe=10.25,
      due_basis="consumer group estimate", due="2027-02-15", due_note="Expected around mid-February 2027 (Citizens Utility Board)", notes=_mf % "28% ($7.25M)", src=_mi[0], url=_mi[1]),
 dict(state="IL", utility="MidAmerican Energy (Illinois gas)", holding="Berkshire Hathaway Energy", service="Gas", docket="26-0332", filed="2026-03-20", req_rev=7.5, req_roe=10.5,
      due_basis="consumer group estimate", due="2027-02-15", due_note="Expected around mid-February 2027 (Citizens Utility Board)", notes=_mf % "31% ($2.3M)", src=_mi[0], url=_mi[1]),
]
_S.update({
 "26-001-U": dict(events=[_e("2026-11-04", "hearings", "Evidentiary hearing (Nov 4–5), Little Rock", *_ea), _e("2027-01-01", "rates", "Company's target for new rates", *_eb, est=True)], sched_note="The commission has not published a decision date we could find."),
 "A.26-06-015": dict(events=[_e("2026-12-09", "comment", "Virtual public hearings (Dec 9–10)", *_sd), _e("2028-01-01", "rates", "Requested start for new rates", *_se, est=True)], sched_note="No commission schedule found yet."),
 "A.26-06-014": dict(events=[_e("2028-01-01", "rates", "Requested start for new rates", *_se, est=True)], sched_note="No commission schedule found yet."),
 "GR-2027-0075": dict(events=[_e("2027-10-01", "rates", "New rates expected by October 2027", *_sp, est=True)], sched_note="Hearings are not scheduled yet."),
 "26-0331": dict(events=[], sched_note="A decision is expected around mid-February 2027."),
 "26-0332": dict(events=[], sched_note="A decision is expected around mid-February 2027."),
})

# Pending cases batch 6, collected Dec 23, 2026. Same placement as pending-01.
_ew = ("WKTN, notice of public hearings", "https://wktn.com/featured/public-hearings-scheduled-on-enbridge-gas-ohio-rate-increase-application/")
_eq = ("Enbridge third quarter 2026 report", "https://newsfile.futunn.com/public/NN-PersistNoticeAttachment/7781/20261106/911_CSA_SEDAR_PLUS_NOTICE_RECORD_ID_2542608_en-us_0.pdf")
_cg = ("Brakey Energy, Ohio energy report, Oct 2026", "https://www.brakeyenergy.com/ohio-energy-report-october/")
CAL += [
 dict(state="OH", utility="Enbridge Gas Ohio", holding="Enbridge", service="Gas", docket="25-1097-GA-AIR", filed="2025-12-31", req_rev=163.1, req_roe=None,
      due_basis="company expectation", due="2027-03-31", due_note="Company expects a decision by the end of March 2027",
      notes="A September 2026 settlement with commission staff and business customers would raise rates by about $145M, with a 9.59% ROE and a 52.87% equity share. The state consumer advocate opposes it. Staff had supported $113M to $129M.", src=_ew[0], url=_ew[1]),
 dict(state="OH", utility="Columbia Gas of Ohio", holding="NiSource", service="Gas", docket="26-0965-GA-AIR", filed="2026-10-19", req_rev=158.8, req_roe=10.25,
      due_basis="no date published", due=None, due_note="No decision date published; the company wants new rates from January 2028",
      notes="A three-year plan: $158.8M (9.37%) in 2028, $103.2M in 2029 and $89.3M in 2030, after folding three surcharges into base rates.", src=_cg[0], url=_cg[1]),
]
_S.update({
 "25-1097-GA-AIR": dict(events=[dict(d="2026-09-29", stage="hearings", what="Evidentiary hearing, Columbus", src=_ew[0], url=_ew[1]), dict(d="2027-03-01", stage="rates", what="New rates expected to start", src=_eq[0], url=_eq[1], est=True)], sched_note="The commission has not published a decision date."),
 "26-0965-GA-AIR": dict(events=[dict(d="2028-01-01", stage="rates", what="Requested start for new rates", src=_cg[0], url=_cg[1], est=True)], sched_note="Hearings are not scheduled yet."),
})

# Pending cases batch 7, collected Dec 23, 2026. Same placement as pending-01.
_dn = ("Dominion Energy North Carolina, public notice", "https://www.dominionenergy.com/-/media/content/rates-and-tariffs/pdfs/north-carolina/notice-of-application-for-general-rate-increase-and-public-hearings.pdf")
_dh = ("North Carolina Utilities Commission hearing calendar", "https://www.ncuc.gov/hearings/hearings.html")
CAL += [
 dict(state="NC", utility="Dominion Energy North Carolina", holding="Dominion Energy", service="Electric", docket="E-22, Sub 765", filed="2026-04-30", req_rev=36.818, req_roe=10.5,
      due_basis="company expectation", due="2027-02-28", due_note="The company's notice expects a decision in January or February 2027",
      notes="The company asked for about 12% more. It planned to charge the new rates from December 1, 2026, with refunds if the commission allows less.", src=_dn[0], url=_dn[1]),
]
_S.update({
 "E-22, Sub 765": dict(events=[dict(d="2026-11-20", stage="hearings", what="Expert witness hearing, Raleigh", src=_dh[0], url=_dh[1]), dict(d="2027-03-01", stage="rates", what="Final rates expected to start", src=_dn[0], url=_dn[1], est=True)], sched_note="The commission has not published a decision date."),
})
# Pending cases batch 8, collected Dec 23, 2026. Same placement as pending-01.
_im = ("Indiana Utility Regulatory Commission interim order, Dec 9, 2026", "https://www.in.gov/iurc/files/ord_46454_120926.pdf")
CAL += [
 dict(state="IN", utility="Indiana Michigan Power", holding="American Electric Power", service="Electric", docket="Cause 46454", filed="2026-08-26", req_rev=-42.0, req_roe=None,
      due_basis="no date published", due=None, due_note="No decision date published",
      notes="A three-year plan for 2027 to 2029 that starts with a cut of about $42M. Large load customers are left out of the cut. Homes would get an extra credit of about $17M a year. A temporary bill credit starts January 1, 2027, until the final order.", src=_im[0], url=_im[1]),
]
_S.update({
 "Cause 46454": dict(events=[dict(d="2027-01-01", stage="interim", what="Temporary bill credit starts", src=_im[0], url=_im[1])], sched_note="The commission has not published a decision date."),
})
# Pending cases batch 9, collected Dec 23, 2026. Same placement as pending-01.
CAL += [
]
# Pending cases batch 10, collected Dec 23, 2026. Same placement as pending-01.
_txp="https://interchange.puc.texas.gov/Documents/"
CAL += [
 dict(state="TX", utility="Pedernales Electric Cooperative", holding="Member-owned cooperative", service="Electric", docket="PUCT 59756", filed="2026-05-28", req_rev=89.591606, req_roe=None,
      due_basis="no date published", due=None, due_note="In hearings; no decision date published",
      notes="Transmission rates only. The cooperative asks for $96.5M a year. The increase is measured from its last full case in 2001.", src="Texas PUC preliminary order, Aug 20, 2026", url=_txp+"59756_52_1675916.PDF"),
 dict(state="TX", utility="CPS Energy", holding="City of San Antonio", service="Electric", docket="PUCT 59968", filed="2026-07-17", req_rev=None, req_roe=None,
      due_basis="no date published", due=None, due_note="In hearings; no decision date published",
      notes="Transmission rates only. The city-owned utility asks to raise its rate from $3.18 to $3.35 per kilowatt a year. Its last full case was in 2007.", src="Texas PUC preliminary order, Dec 3, 2026", url=_txp+"59968_70_1706730.PDF"),
 dict(state="TX", utility="Bryan Texas Utilities", holding="City of Bryan", service="Electric", docket="PUCT 58830", filed="2025-10-30", req_rev=-6.921315, req_roe=None,
      due_basis="no date published", due=None, due_note="In hearings; no decision date published",
      notes="Transmission rates only. The city-owned utility asks for $31.8M a year, less than its 2023 rates bring in. Its last full case was in 2001.", src="Texas PUC preliminary order, May 7, 2026", url=_txp+"58830_31_1639510.PDF"),
]
# Pending cases batch 11, collected Dec 23, 2026. Same placement as pending-01.
CAL += [
 dict(state="AK", utility="Alaska Electric Light and Power", holding="Avista Corp.", service="Electric", docket="TA545-1", filed="2026-05", req_rev=10.0, req_roe=13.2,
      due_basis="company expectation", due=None, due_note="Company expects a decision by August 2027",
      notes="An increase of 25.1% in base rates in Juneau, with 58.33% equity. The company also asked for 12.5% from late June 2026 as a temporary, refundable step.", src="Avista investor presentation, May 2026", url="https://www.sec.gov/Archives/edgar/data/104918/000119312526221870/ava-ex99_1.htm"),
]
# Pending cases batch 12, collected Dec 24, 2026. Same placement as pending-01.
CAL += [
 dict(state="NM", utility="New Mexico Gas Company", holding="Bernhard Capital Partners", service="Gas", docket="n/s", filed="2026-12-21", req_rev=94.4, req_roe=10.75,
      due_basis="company expectation", due=None, due_note="Company expects a decision during 2027 and new rates in January 2028",
      notes="A typical home bill would rise 25.5%, or $12.31 a month at 50 therms. The fixed monthly charge would go from $12.40 to $17.30. The current allowed ROE is 9.375%.", src="New Mexico Gas Company; Santa Fe New Mexican, Dec 21, 2026", url="https://www.nmgco.com/en/new_rates_proposed"),
]

# Pending cases batch 13, collected Dec 24, 2026. Same placement as pending-01.
_md=("MDU Resources third quarter 2026 slides","https://s25.q4cdn.com/697625600/files/content_files/Q3-2026-Earnings-Slide-Deck.pdf")
_ut=("Unitil third quarter 2026 earnings call","https://www.fool.com/earnings/call-transcripts/2026/11/03/unitil-corp-utl-q3-2026-earnings-call-transcript/")
CAL += [
 dict(state="ND", utility="Montana-Dakota Utilities (North Dakota)", holding="MDU Resources", service="Electric", docket="PU-26-241", filed="2026-06-30", req_rev=34.5, req_roe=10.8,
      due_basis="no date published", due=None, due_note="No decision date published; the review is expected to run into 2027",
      notes="A 14.5% rise overall and about $19.10 a month for a typical home. Interim rates of about $26.3M a year began Sep 1, 2026, refundable. The company asks for a 50.159% equity share.", src="Montana-Dakota Utilities testimony, North Dakota PSC", url="https://www.psc.nd.gov/webdocs/case/26-0241/001-020.pdf"),
 dict(state="MT", utility="Montana-Dakota Utilities (Montana)", holding="MDU Resources", service="Electric", docket="2025.09.072", filed="2025-09-30", req_rev=14.1, req_roe=None,
      due_basis="no date published", due=None, due_note="No decision date published; settlement awaiting a commission vote as of Nov 2026",
      notes="All parties settled on Jun 5, 2026 at $10.0M a year and a 9.65% ROE. Interim rates of $10.4M a year began Apr 1, 2026, refundable.", src=_md[0], url=_md[1]),
 dict(state="AK", utility="Golden Valley Electric Association", holding="Member-owned cooperative", service="Electric", docket="n/s", filed="2025-12-01", req_rev=10.7, req_roe=None,
      due_basis="commission deadline", due=None, due_note="The co-op expects the review to run through February 2027",
      notes="Member-owned, so there is no ROE. Asks for 6.7% more overall, or 8.3% on the home energy rate. An interim 7.4% rise began Jan 15, 2026, refundable.", src="Alaska Energy Transparency Project, Dec 13, 2025; Golden Valley Electric Association", url="https://www.akenergytransparency.org/news/gvea-files-rate-case-with-the-rca"),
 dict(state="NH", utility="Northern Utilities (New Hampshire)", holding="Unitil Corp.", service="Gas", docket="DG 26-008", filed="2026-04-01", req_rev=9.8, req_roe=None,
      due_basis="company expectation", due=None, due_note="Company expects permanent rates from Apr 1, 2027",
      notes="Temporary rates of $5.5M a year began Jun 1, 2026. The company also asks for two yearly step increases. The ROE allowed today is 9.3%.", src="Unitil investor presentation, May 5, 2026", url="https://investors.unitil.com/static-files/25065fc8-b4db-4d4a-9855-bd798a1395c3"),
 dict(state="ME", utility="Northern Utilities (Maine)", holding="Unitil Corp.", service="Gas", docket="2026-00049", filed="2026-06-01", req_rev=10.4, req_roe=None,
      due_basis="no date published", due=None, due_note="No decision date published",
      notes="About $11 a month more on average in delivery charges. The ROE allowed today is 9.35%.", src=_ut[0], url=_ut[1]),
]

CAL += [
 dict(state="KY", utility="Navitas KY NG", holding="Navitas Utility", service="Gas", docket="2025-00332", filed="2026-08-26", req_rev=0.575149, req_roe=None,
      due_basis="commission deadline", due="2027-02-26", due_note="New rates can start on this day if the commission has not ruled",
      notes="First filed in October 2025 and amended on Aug 26, 2026. Commission staff found a need for $697,660. Interim rates approved Dec 22, 2025, refundable.", src="Kentucky PSC order, Oct 21, 2026", url="https://psc.ky.gov/pscscf/2025%20Cases/2025-00332//20261021_PSC_ORDER.pdf"),
]

# Pending 15: TX Rayburn Country transmission rates.
_txp="https://interchange.puc.texas.gov/Documents/"
CAL += [
 dict(state="TX", utility="Rayburn Country Electric Cooperative", holding="Member-owned cooperative", service="Electric", docket="PUCT 59742", filed="2026-06-09", req_rev=None, req_roe=None,
      due_basis="no date published", due=None, due_note="Settlement reached in principle; status report due Feb 12, 2027",
      notes="Transmission rates only. The cooperative asks for $112.0M a year.", src="Texas PUC staff recommendation, Aug 10, 2026", url=_txp+"59742_7_1672316.PDF"),
]

for _c in CAL:
    _k = _c["docket"] if _c["docket"] != "n/s" else "n/s|" + _c["utility"]
    _c.update(sched_checked="2026-12-22", events=[], sched_note="")
    _c.update(_S.get(_k, {}))

# Pending 16: gaps filled and schedules refreshed for open cases, checked Dec 29, 2026.
# Paste at the VERY END of data/pending.py, below the final "for _c in CAL" loop.
# set = changed fields, fsrc = source of each changed figure or date, drop = (date, stage) of events to replace, add = new events.
def _ev(d, stage, what, src, url, est=False):
    e = dict(d=d, stage=stage, what=what, src=src, url=url)
    if est: e["est"] = True
    return e
_ut = "https://apiproxy.utc.wa.gov/cases/GetDocument?docID=%d&year=2026&docketNumber=%d"
_dps = ("NYSEG and RG&E letter to the NY PSC, Dec 18, 2026", "https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId={608A8AA2-0000-C817-9360-4A54EDF6EEAA}")
_dpsb = ("NY DPS staff brief", "https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId={C0E94F9D-0000-CB52-94C7-368AAFBBE804}")
_gsc = ("CPUC scoping memo, Aug 24, 2026", "https://docs.cpuc.ca.gov/PublishedDocs/Efile/G000/M615/K649/615649003.PDF")
_duk = ("Duke Energy quarterly report, Sep 30, 2026", "https://www.sec.gov/Archives/edgar/data/1326160/000132616026000051/R90.htm")
_nmn = ("New Mexico PRC legal notices", "https://www.prc.nm.gov/nmprc-legal-notices/")
_cal28 = dict(set=dict(due="2028-01-31", due_basis="commission schedule", due_note="Expected: commission decision in January 2028 (CPUC scoping memo)"),
  add=[_ev("2027-04-26", "hearings", "Evidentiary hearing starts (up to four weeks)", *_gsc), _ev("2027-12-01", "rec", "Proposed decision due", *_gsc),
       _ev("2028-01-31", "order", "Commission decision (January 2028, day not set)", *_gsc, est=True)],
  sched_note="The SoCalGas and SDG&E cases are heard together on the schedule in the commission's scoping memo.")
_ott = ("Otter Tail investor presentation, Q4 2026", "https://s25.q4cdn.com/922585978/files/content_files/Otter-Tail-Corporation-Q4-2026-Investor-Presentation.pdf")
_pge = ("CPUC page on PG&E rate cases", "https://www.cpuc.ca.gov/industries-and-topics/electrical-energy/electric-rates/general-rate-case/pacific-gas-and-electric-grc-proceedings")
_ago = ("Washington Attorney General case page", "https://www.atg.wa.gov/cascade-natural-gas-docket-UG-260127")
_dpa = ("Delaware Public Advocate release, Dec 23, 2026", "https://news.delaware.gov/2026/12/23/delaware-public-advocate-recommends-rejecting-96-of-delmarva-powers-proposed-electric-rate-increase/")
_akn = ("Alaska News report", "https://alaska.news/c/alaska-news/regulators-accept-gvea-deal-cutting-42-million-in-depreciation-as-two-disputes-remain")
_inf = ("The Inference report, Dec 24, 2026", "https://theinference.org/article/arkansas-regulators-zero-out-entergy-s-44-6-million-rate-request")
_apv = ("Appalachian Power rate page", "https://www.appalachianpower.com/company/about/rates/va/")
PUPD = [
 dict(key=("MI", "DTE Electric", "Electric"), set=dict(docket="U-22046", req_roe=10.25),
      fsrc=dict(docket=("DTE Electric application letter, Apr 28, 2026", "https://mi-psc.my.site.com/sfc/servlet.shepherd/version/download/068cs00001xvw01AAA"),
                req_roe=("DTE Electric application letter, Apr 28, 2026", "https://mi-psc.my.site.com/sfc/servlet.shepherd/version/download/068cs00001xvw01AAA"))),
 dict(key=("MN", "Minnesota Power (ALLETE)", "Electric"), set=dict(req_roe=9.78),
      fsrc=dict(req_roe=("Minnesota Power testimony (Taran)", "https://minnesotapower.blob.core.windows.net/content/Content/Documents/CustomerService/RateRequest/2026/filing-documents/volume-2-taran-direct-testimony-and-schedules-public.pdf"))),
 dict(key=("MN", "Otter Tail Power", "Electric"), set=dict(req_rev=38.7, req_roe=10.65, due_note="Company expects the commission's decision in April 2027",
        notes_sub=("Asks for about $44.8M (17.7%) more in Minnesota retail electric rates.", "First asked for about $44.8M (17.7%) more in Minnesota retail electric rates; the company has since lowered this to $38.7M (15.3%).")),
      fsrc=dict(req_rev=_ott, req_roe=_ott, due=_ott), drop=[("2026-11-09", "rec"), ("2027-03-15", "order")],
      add=[_ev("2027-01-31", "rec", "Administrative law judge's report expected (January 2027, day not set)", *_ott, est=True),
           _ev("2027-04-30", "order", "Commission decision expected (April 2027, day not set)", *_ott, est=True)],
      sched_note="Final rates are expected in the second half of 2027."),
 dict(key=("CA", "Pacific Gas and Electric", "Electric"), set=dict(req_rev=885.0,
        notes_sub=("2027 general rate case covering electric and gas. Asks for", "2027 general rate case covering electric and gas. In July 2026 PG&E lowered its request to an $885M increase for 2027. It first asked for")),
      fsrc=dict(req_rev=_pge, due=("CPUC fact sheet", "https://www.cpuc.ca.gov/-/media/cpuc-website/proceedings-and-rulemaking/documents/pge-2027-gre-pph/fact-sheet-pge-2027-grc-a2505009---english.pdf")),
      add=[_ev("2027-01-01", "interim", "Interim rates start: 51.5% of the requested increase", *_pge)],
      sched_note="The CPUC expects the proposed decision in the second quarter of 2027. The parties then have 20 days to comment before a vote."),
 dict(key=("OR", "Pacific Power (PacifiCorp)", "Electric"), set=dict(req_roe=9.7),
      fsrc=dict(req_roe=("Pacific Power reply testimony (Bulkley), Sep 21, 2026", "https://www.pacificpower.net/content/dam/pcorp/documents/en/pacificpower/rates-regulation/oregon/filings/docket-ue-470-advice-26-011/9-21-26-reply-testimony/1200_Ann_E_Bulkley_Reply_Testimony_and_Exhibits.pdf"))),
 dict(key=("MO", "Ameren Missouri", "Electric"), set=dict(req_roe=10.25),
      fsrc=dict(req_roe=("Ameren Missouri rate review slides, Jun 26, 2026", "https://s21.q4cdn.com/448935352/files/doc_events/2026/Jun/26/MO-Electric-Rate-Review-Filing-vFINAL.pdf")),
      add=[_ev("2027-06-01", "rates", "New rates expected by this date", "Ameren Missouri rate review slides, Jun 26, 2026", "https://s21.q4cdn.com/448935352/files/doc_events/2026/Jun/26/MO-Electric-Rate-Review-Filing-vFINAL.pdf")]),
 dict(key=("MO", "Evergy Missouri West", "Electric"), set=dict(req_roe=10.25),
      fsrc=dict(req_roe=("Evergy testimony (Bulkley)", "https://efis.psc.mo.gov/Document/Display/896402"))),
 dict(key=("NY", "New York State Electric & Gas", "Electric"),
      set=dict(req_roe=10.0, due="2027-06-27", due_basis="end of rate suspension", due_note="Rate suspension now runs to Jun 27, 2027; settlement talks are going on"),
      fsrc=dict(req_roe=_dpsb, due=_dps), add=[_ev("2027-06-27", "order", "Rate suspension ends (extended from Apr 28)", *_dps)],
      sched_note="On Dec 18, 2026 the companies agreed to extend the suspension by 60 days. A settlement update is due Dec 31, 2026."),
 dict(key=("NY", "Rochester Gas and Electric", "Electric"),
      set=dict(req_roe=10.0, due="2027-06-27", due_basis="end of rate suspension", due_note="Rate suspension now runs to Jun 27, 2027; settlement talks are going on"),
      fsrc=dict(req_roe=_dpsb, due=_dps), add=[_ev("2027-06-27", "order", "Rate suspension ends (extended from Apr 28)", *_dps)],
      sched_note="On Dec 18, 2026 the companies agreed to extend the suspension by 60 days. A settlement update is due Dec 31, 2026."),
 dict(key=("MD", "Baltimore Gas and Electric (electric)", "Electric"),
      set=dict(due_basis="commission release", due_note="Commission expects to decide in January 2027; the initial 180-day suspension runs from Aug 1, 2026"),
      fsrc=dict(due=("Maryland PSC release, July 2026", "https://psc.maryland.gov/news/2026/bge-seeks-156-million-electric-rate-increase/"))),
 dict(key=("WA", "Puget Sound Energy", "Electric"), set=dict(req_roe=10.8, notes_sub=(" Requested ROE is not in the documents we could read.", "")),
      fsrc=dict(req_roe=("PSE testimony (Bulkley, AEB-17T)", _ut % (4749, 260005)))),
 dict(key=("WA", "Puget Sound Energy", "Gas"), set=dict(req_roe=10.8), fsrc=dict(req_roe=("PSE testimony (Bulkley, AEB-17T)", _ut % (4749, 260005)))),
 dict(key=("CT", "Connecticut Light & Power (Eversource)", "Electric"),
      set=dict(req_roe=10.25, due="2027-06-28", due_note="Final decision expected around Jun 28, 2027"),
      fsrc=dict(req_roe=("Acadia Center case guide", "https://acadiacenter.org/eversources-2026-rate-case-whats-at-stake-and-how-to-weigh-in"), due=("Acadia Center case guide", "https://acadiacenter.org/eversources-2026-rate-case-whats-at-stake-and-how-to-weigh-in")),
      drop=[("2027-06-30", "order")],
      add=[_ev("2027-02-01", "hearings", "Evidentiary hearings begin (February 2027, day not found)", "Acadia Center case guide", "https://acadiacenter.org/eversources-2026-rate-case-whats-at-stake-and-how-to-weigh-in", est=True),
           _ev("2027-06-28", "order", "Final decision expected around this date", "Acadia Center case guide", "https://acadiacenter.org/eversources-2026-rate-case-whats-at-stake-and-how-to-weigh-in", est=True)]),
 dict(key=("NM", "El Paso Electric (New Mexico)", "Electric"), set=dict(notes_sub=("heard in December", "is set for hearing in January 2027")), fsrc={},
      drop=[("2026-12-09", "hearings")], add=[_ev("2027-01-07", "hearings", "Evidentiary hearing begins (moved from December)", *_nmn)]),
 dict(key=("OK", "Oklahoma Gas and Electric", "Electric"), set=dict(docket="PUD2026-000067", due_note="No decision date published; new rates are to start no later than April 2027"),
      fsrc=dict(docket=("Oklahoma Corporation Commission legal notice", "https://marketplace.enidnews.com/enid-ok/public-notices/before-the-corporation-commiss/AC1E035C1db7e02B30JZsH2869C7")),
      add=[_ev(d, s, w, "Oklahoma Corporation Commission legal notice", "https://marketplace.enidnews.com/enid-ok/public-notices/before-the-corporation-commiss/AC1E035C1db7e02B30JZsH2869C7") for d, s, w in
           (("2027-02-25", "comment", "Public comment hearing (9:30 am)"), ("2027-03-23", "hearings", "Hearing on the merits resumes"))],
      sched_note="Dates are from the commission's legal notice."),
 dict(key=("MI", "Consumers Energy", "Gas"), set=dict(docket="U-22261"),
      fsrc=dict(docket=("Michigan PSC case page", "https://mi-psc.my.site.com/s/case/500cs00002PsqqFAAR/in-the-matter-of-the-application-of-consumers-energy-company-for-authority-to-increase-its-rates-for-the-distribution-of-natural-gas-and-for-other-relief"))),
 dict(key=("OH", "Duke Energy Ohio", "Electric"), set=dict(req_roe=10.5), fsrc=dict(req_roe=_duk)),
 dict(key=("NM", "Southwestern Public Service (New Mexico)", "Electric"), set=dict(docket="25-00079-UT"),
      fsrc=dict(docket=("New Mexico PRC notice, Mar 2, 2026", "https://www.prc.nm.gov/wp-content/uploads/2026/03/25-00066-UT-and-25-00079-UT-2026-03-02-Notice_.pdf")),
      sched_note="No final order found on the commission's pages by Dec 29, 2026."),
 dict(key=("NM", "New Mexico Gas Company", "Gas"), set=dict(docket="26-0000187"), fsrc=dict(docket=("New Mexico Gas Company regulatory filings page", "https://www.nmgco.com/en/regulatory_filings"))),
 dict(key=("WY", "Rocky Mountain Power (Wyoming)", "Electric"), set=dict(docket="20000-710-ER-26"),
      fsrc=dict(docket=("Wyoming PSC notice of application", "https://wyomingdigitalcollections.ptfs.com/aw-server/rest/product/purl/WSL/s/4dc91eea-41fb-4523-aa62-e0ad729d766a")),
      add=[_ev("2026-12-01", "hearings", "Public hearing, Cheyenne", "Wyoming PSC public notices", "https://psc.wyo.gov/home/public-notices")],
      sched_note="The commission has not published a decision date."),
 dict(key=("CA", "San Diego Gas & Electric", "Electric"), fsrc=dict(due=_gsc), **_cal28),
 dict(key=("CA", "Southern California Gas", "Gas"), fsrc=dict(due=_gsc), **_cal28),
 dict(key=("IN", "Indiana Michigan Power", "Electric"), set={}, fsrc={}, drop=[("2027-01-01", "interim")],
      add=[_ev("2027-01-01", "interim", "Temporary bill credit starts, until the final order", "Indiana commission interim order, Dec 9, 2026", "https://www.in.gov/iurc/files/ord_46454_120926.pdf")],
      sched_note="The commission approved the interim credit on Dec 9, 2026. It has not published a decision date."),
 dict(key=("WA", "Cascade Natural Gas", "Gas"), set=dict(req_roe=10.5, notes_sub=("The commission is holding its January hearing date for a possible settlement.", "A settlement with all parties except Public Counsel would set a 9.5% ROE and raise the average home bill by about 37% less than first asked.")),
      fsrc=dict(req_roe=("Cascade testimony (Bulkley)", "https://www.cngc.com/wp-content/uploads/PDFs/Rates-Tariffs/Pending-Tariff-Changes/2026/Ann-Buckley.pdf"), notes=_ago),
      drop=[("2027-01-26", "hearings")], add=[_ev("2027-01-12", "comment", "Public comment hearing (6 pm)", *_ago), _ev("2027-01-26", "hearings", "Evidentiary hearing, only if the commissioners ask for one", *_ago)],
      sched_note="Dates are from the Washington Attorney General's case page."),
 dict(key=("DE", "Delmarva Power (Delaware)", "Electric"), set=dict(notes_sub=("Interim rates now collect", "The state's Public Advocate recommends $3M and an 8.0% ROE. Interim rates now collect")), fsrc=dict(notes=_dpa),
      add=[_ev("2027-02-28", "comment", "Company's reply testimony due (late February, day not found)", *_dpa, est=True), _ev("2027-04-30", "hearings", "Evidentiary hearing begins (late April 2027, day not found)", *_dpa, est=True)],
      sched_note="The Public Advocate says the case will continue well into 2027. No decision date is published."),
 dict(key=("AK", "Golden Valley Electric Association", "Electric"), set=dict(docket="TA399-13", due="2027-02-24", due_note="Final order due Feb 24, 2027, per news report"),
      fsrc=dict(docket=("Alaska public notice", "https://aws.state.ak.us/OnlinePublicNotices/Notices/View.aspx?id=221912"), due=_akn),
      add=[_ev("2026-11-17", "hearings", "Hearing begins", *_akn), _ev("2027-02-24", "order", "Final order due", *_akn)],
      sched_note="Regulators accepted a partial settlement on Nov 10, 2026. The customer charge and one depreciation question are still disputed."),
 dict(key=("AR", "Entergy Arkansas", "Electric"), set=dict(due=None, due_basis="conditional order issued", due_note="Conditional order issued Dec 23, 2026; we have not yet found an official paper showing it is final"), fsrc=dict(due=_inf),
      add=[_ev("2026-12-23", "order", "Conditional order: no increase, 9.70% ROE", *_inf)],
      sched_note="The order becomes final only if Entergy and commission staff accept it; they had until 4 pm on Dec 28, 2026."),
 dict(key=("VA", "Appalachian Power", "Electric"), set=dict(notes_sub=("New rates would start", "A proposed settlement would leave home base rates unchanged for a year, then add about 92 cents a month. New rates would start")), fsrc=dict(notes=_apv),
      sched_note="The company also expects the final decision in January 2027."),
 dict(key=("KY", "Navitas KY NG", "Gas"), set={}, sched_note="An informal conference was held in early December 2026. No hearing date or final order is on the commission's case page."),
 dict(key=("IL", "MidAmerican Energy (Illinois)", "Electric"), set={}),
 dict(key=("IL", "MidAmerican Energy (Illinois gas)", "Gas"), set={}),
 dict(key=("NJ", "New Jersey Natural Gas", "Gas"), set={}),
 dict(key=("NC", "Dominion Energy North Carolina", "Electric"), set={}),
 dict(key=("OH", "Enbridge Gas Ohio", "Gas"), set={}),
 dict(key=("TX", "Southwestern Electric Power (Texas)", "Electric"), set={}),
 dict(key=("TX", "Electric Transmission Texas", "Electric"), set={}, sched_note="A revised proposed order was filed on Nov 5, 2026 and awaits a commission vote."),
 dict(key=("TX", "Rayburn Country Electric Cooperative", "Electric"), set=dict(due_note="Case paused on Dec 14, 2026; no decision date published"),
      fsrc=dict(due=("Texas PUC Order No. 4, Dec 14, 2026", "https://interchange.puc.texas.gov/Documents/59742_14_1709434.PDF")), sched_note="The commission paused the case on Dec 14, 2026."),
 dict(key=("TX", "Pedernales Electric Cooperative", "Electric"), set={}, sched_note="The hearing is on hold and the cooperative files weekly status updates, the latest on Dec 21, 2026."),
 dict(key=("TX", "CPS Energy", "Electric"), set={}, sched_note="Commission staff filed their testimony in December 2026."),
 dict(key=("TX", "Bryan Texas Utilities", "Electric"), set={}, sched_note="Commission staff filed supplemental testimony in December 2026."),
]
CHECKED = "2026-12-29"
for _u in PUPD:
    _m = [c for c in CAL if (c["state"], c["utility"], c["service"]) == _u["key"]]
    assert len(_m) == 1, _u["key"]
    _c = _m[0]
    _s = dict(_u["set"]); _n = _s.pop("notes_sub", None)
    if _n:
        assert _n[0] in _c["notes"], _u["key"]
        _c["notes"] = _c["notes"].replace(*_n)
    _c.update(_s); _c.setdefault("fsrc", {}).update(_u.get("fsrc", {}))
    for _d in _u.get("drop", []):
        assert any((e["d"], e["stage"]) == _d for e in _c["events"]), (_u["key"], _d)
    _c["events"] = sorted([e for e in _c["events"] if (e["d"], e["stage"]) not in _u.get("drop", [])] + _u.get("add", []), key=lambda e: e["d"])
    if "sched_note" in _u: _c["sched_note"] = _u["sched_note"]
    _c["sched_checked"] = CHECKED

# Pending 17: 11 open cases that were missing, found and read Dec 29, 2026.
# Paste at the VERY END of data/pending.py, after the pending-16 block (each entry carries its own schedule).
_pnm = ("New Mexico PRC notice to PNM customers, Dec 22, 2026", "https://www.prc.nm.gov/wp-content/uploads/2026/12/Amended-Notice-26-205-Dec-22-26.pdf")
_aram = ("UNS Gas annual adjustment filing, Sep 1, 2026", "https://docs.uesaz.com/wp-content/uploads/2026-UNS-Gas-ARAM-Update-Filiing.pdf")
_uesr = ("UniSource release, Sep 1, 2026", "https://www.uesaz.com/news/unisource-requests-first-annual-gas-rate-adjustment/")
_jcp = ("JCP&L petition to the New Jersey BPU, Aug 6, 2026", "https://www.firstenergycorp.com/content/dam/customer/OpCoHome/files/JCPLRegulatory/2026-08-06-JCPL-Verified-Petition.pdf")
_jcr = ("FirstEnergy release, Aug 7, 2026", "https://investors.firstenergycorp.com/investor-materials/news-releases/news-details/2026/JCPL-Rate-Proposal-Delays-Bill-Impact-for-Residential-Customers-Until-2028-While-Supporting-Reliability-Investments/default.aspx")
_jcd = ("JCP&L regulatory documents page", "https://www.firstenergycorp.com/jersey_central_power_light/regulatory.html")
_opc = ("Maryland Office of People's Counsel case page", "https://opc.maryland.gov/Consumer-Learning/Utility-Rates-and-Basics/Potomac-Edison")
_opb = ("Maryland Office of People's Counsel bulletin", "https://content.govdelivery.com/accounts/MDOPC/bulletins/433fd64")
_hin = ("Hawaii PUC notice of public hearings, Docket No. 2026-0162", "https://puc.hawaii.gov/public-notice/notice-of-public-hearings-on-hawaiian-electric-companies-rebasing-proposal-docket-no-2026-0162/")
_hei = ("Hawaiian Electric Industries investor presentation, December 2026", "https://www.sec.gov/Archives/edgar/data/354707/000035470726000090/heidecemberinvestorprese.htm")
_dv = "https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId={%s}"
_nml = ("Niagara Mohawk filing letter to the NY PSC, Dec 28, 2026", _dv % "E019BEA2-0000-CC2A-90C4-280820DC090E")
_kel = ("KEDNY and KEDLI filing letter to the NY PSC, Dec 28, 2026", _dv % "2027BEA2-0000-C73C-B36E-53350C73F465")
_nmc = ("Niagara Mohawk capital structure testimony", _dv % "F019BEA2-0000-C81C-9B77-19F89FCACEC5")
_knc = ("KEDNY capital structure testimony", _dv % "1027BEA2-0000-C66D-81F9-7517213C003C")
_klc = ("KEDLI capital structure testimony", _dv % "104CBEA2-0000-C53B-8BF8-AA0948E835E9")
_ngk = ("National Grid SEC filing, Dec 29, 2026", "https://www.sec.gov/Archives/edgar/data/1004315/000165495426010852/a5954i.htm")
_nyv = lambda: [_ev("2028-01-31", "order", "Commission decision expected (early 2028, day not set)", *_ngk, est=True), _ev("2028-04-01", "rates", "New rates proposed to start", *_ngk)]
_nys = "New York's new review period for major rate cases is 15 months. Hearing dates are not published yet."
_hiv = lambda: [_ev("2027-01-01", "rates", "First step proposed to start, if approved", *_hin), _ev("2028-01-01", "rates", "Second step proposed to start", *_hin)]
_his = "Public hearings ran from Sep 22 to Nov 4, 2026. As of December 2026 the company was still waiting for the commission's schedule."
_hid = "Company expects a final decision in early 2027"
_P17 = [
 dict(state="NM", utility="Public Service Co. of New Mexico (PNM)", holding="TXNM Energy", service="Electric", docket="26-0000205", filed="2026-11-24", req_rev=286.3, req_roe=9.9,
      due_basis="company request", due=None, due_note="No decision date published; the company asks for new rates from Oct 1, 2027",
      notes="Base rates would rise $286.3M. Lower fuel and rider charges cut the net rise to $172.2M, or about 13% on bills. Asks for a 52% equity share and a 7.53% overall return. Includes a low-income discount and new rates for data centers and other large loads.",
      src=_pnm[0], url=_pnm[1], fsrc=dict(filed=("TXNM Energy SEC filing, Nov 24, 2026", "https://www.sec.gov/Archives/edgar/data/1108426/000110842626000072/pnm-20261124.htm")),
      events=[_ev("2027-02-22", "comment", "Public comment hearing, Albuquerque", *_pnm), _ev("2027-03-08", "comment", "Public comment hearing, Deming", *_pnm),
              _ev("2027-05-10", "hearings", "Evidentiary hearing (May 10–21)", *_pnm), _ev("2027-10-01", "rates", "New rates proposed to start", *_pnm)],
      sched_note="Other parties' testimony is due Apr 2, 2027."),
 dict(state="AZ", utility="UNS Gas", holding="Fortis", service="Gas", docket="G-04204A-24-0237", filed="2026-09-01", roe_set=9.61, req_rev=6.07444, req_roe=None,
      due_basis="company request", due=None, due_note="No decision date published; the company asks for new rates from Apr 1, 2027",
      notes="First yearly adjustment under the formula approved in February 2026. It keeps the 9.61% ROE set then. A typical home using 45 therms would pay $2.24 more a month.",
      src=_aram[0], url=_aram[1], events=[_ev("2027-04-01", "rates", "New rates proposed to start", *_uesr)], sched_note="No hearing dates found."),
 dict(state="NJ", utility="Jersey Central Power & Light", holding="FirstEnergy", service="Electric", docket="ER26080420", filed="2026-08-06", req_rev=253.0, req_roe=10.2,
      due_basis="company request", due=None, due_note="No decision date published; the company asks for new rates from May 6, 2027",
      notes="Asks for a 53% equity share and a 7.7% overall return. A separate charge from January 2028 would collect $476M of storm costs over 10 years. With both, a typical home would pay about $14.23 more a month from January 2028; credits would offset the base rate rise until then.",
      src=_jcp[0], url=_jcp[1], fsrc=dict(docket=_jcd), events=[_ev("2027-05-06", "rates", "New base rates proposed to start", *_jcr), _ev("2028-01-01", "rates", "Storm cost charge proposed to start", *_jcp)],
      sched_note="No hearing dates found."),
 dict(state="MD", utility="Potomac Edison (Maryland)", holding="FirstEnergy", service="Electric", docket="Case 9904", filed="2026-09-04", req_rev=52.8, req_roe=10.6,
      due_basis="company request", due=None, due_note="No decision date published; any increase would reach bills in spring 2027",
      notes="A home using 1,000 kWh would pay about $9.47 more a month. The Office of People's Counsel says no more than $12.5M should be allowed, with an 8.0% ROE. The ROE allowed today is 9.5%.",
      positions=[("Office of People's Counsel", 8.0)], src=_opc[0], url=_opc[1], fsrc=dict(req_roe=_opb),
      events=[_ev("2026-12-01", "comment", "Public comment hearing, Cumberland", *_opb), _ev("2026-12-08", "comment", "Virtual public comment hearing", *_opb),
              _ev("2027-01-31", "hearings", "Evidentiary hearing (January 2027, day not found)", *_opc, est=True)], sched_note=""),
 dict(state="NY", utility="Niagara Mohawk (National Grid)", holding="National Grid", service="Electric", docket="26-E-0849", filed="2026-12-28", req_rev=327.1, req_roe=9.75,
      due_basis="company expectation", due=None, due_note="Company expects a decision in early 2028",
      notes="One-year request: 5.1% on average bills, or $13.66 a month for a typical home. The company prefers a four-year plan with rises of about 3.8% a year, and would then ask for a 10.25% ROE. The equity share would stay at 48%.",
      src=_nml[0], url=_nml[1], fsrc=dict(req_roe=_nmc), events=_nyv(), sched_note=_nys),
 dict(state="NY", utility="Niagara Mohawk (National Grid)", holding="National Grid", service="Gas", docket="26-G-0850", filed="2026-12-28", req_rev=96.1, req_roe=9.75,
      due_basis="company expectation", due=None, due_note="Company expects a decision in early 2028",
      notes="One-year request: 7.8% on average bills, or $11.71 a month for a typical home. The company prefers a four-year plan with rises of about 5.1% a year, and would then ask for a 10.25% ROE. The equity share would stay at 48%.",
      src=_nml[0], url=_nml[1], fsrc=dict(req_roe=_nmc), events=_nyv(), sched_note=_nys),
 dict(state="NY", utility="Brooklyn Union Gas (KEDNY, National Grid)", holding="National Grid", service="Gas", docket="26-G-0847", filed="2026-12-28", req_rev=473.0, req_roe=9.75,
      due_basis="company expectation", due=None, due_note="Company expects a decision in early 2028",
      notes="One-year request: 14.0% on average bills, or $34.13 a month for a typical heating customer. The company prefers a four-year plan with rises of about 8.6% a year. The equity share would stay at 48%. Base rates are frozen until Mar 31, 2028.",
      src=_kel[0], url=_kel[1], fsrc=dict(req_roe=_knc), events=_nyv(), sched_note=_nys),
 dict(state="NY", utility="KeySpan Gas East (KEDLI, National Grid)", holding="National Grid", service="Gas", docket="26-G-0848", filed="2026-12-28", req_rev=211.0, req_roe=9.75,
      due_basis="company expectation", due=None, due_note="Company expects a decision in early 2028",
      notes="One-year request: 9.5% on average bills, or $27.08 a month for a typical heating customer. The company prefers a four-year plan with rises of about 6.2% a year. The equity share would go from 48% in the first year to 50% in the last two. Base rates are frozen until Mar 31, 2028.",
      src=_kel[0], url=_kel[1], fsrc=dict(req_roe=_klc), events=_nyv(), sched_note=_nys),
 dict(state="HI", utility="Hawaiian Electric (Oahu)", holding="Hawaiian Electric Industries", service="Electric", docket="2026-0162", filed="2026-07-17", req_rev=112.2, req_roe=None,
      due_basis="company expectation", due=None, due_note=_hid,
      notes="A 4.9% rise on Oahu. Part of a $170M request for all of the company's islands: about $125M from January 2027 and $45M more from January 2028.",
      src=_hin[0], url=_hin[1], fsrc=dict(filed=_hei, due=_hei), events=_hiv(), sched_note=_his),
 dict(state="HI", utility="Hawaii Electric Light", holding="Hawaiian Electric Industries", service="Electric", docket="2026-0162", filed="2026-07-17", req_rev=28.4, req_roe=None,
      due_basis="company expectation", due=None, due_note=_hid,
      notes="A 5.8% rise on Hawaii Island. Part of a $170M request for all of the company's islands: about $125M from January 2027 and $45M more from January 2028.",
      src=_hin[0], url=_hin[1], fsrc=dict(filed=_hei, due=_hei), events=_hiv(), sched_note=_his),
 dict(state="HI", utility="Maui Electric", holding="Hawaiian Electric Industries", service="Electric", docket="2026-0162", filed="2026-07-17", req_rev=29.3, req_roe=None,
      due_basis="company expectation", due=None, due_note=_hid,
      notes="A 6.4% rise on Maui, Molokai and Lanai. Part of a $170M request for all of the company's islands: about $125M from January 2027 and $45M more from January 2028.",
      src=_hin[0], url=_hin[1], fsrc=dict(filed=_hei, due=_hei), events=_hiv(), sched_note=_his),
]
for _c in _P17:
    assert not [c for c in CAL if (c["state"], c["utility"], c["service"]) == (_c["state"], _c["utility"], _c["service"])], _c["utility"]
    _c["sched_checked"] = "2026-12-29"
CAL += _P17

# Pending 18: LG&E and KU (Kentucky), filed Dec 30, 2026, read Dec 31, 2026.
# Paste at the VERY END of data/pending.py, after the pending-17 block.
# LABELS for pending_topics.py: 'Future test year' and 'Riders and surcharges' on all three.
_lkb = "https://psc.ky.gov/pscecf/2026-00337/rick.lovekamp%40lge-ku.com/12302026010118/"
_lka = ("LG&E and KU application to the Kentucky PSC, Dec 30, 2026", _lkb + "07-LGE_KU_Application.pdf")
_lkn = ("LG&E and KU statutory notice to the Kentucky PSC, Dec 30, 2026", _lkb + "05-LGE_KU_Statutory_Notice.pdf")
_lkr = ("LG&E and KU rate of return testimony, Dec 30, 2026", _lkb + "45-Nowak_Direct_Testimony.pdf")
_lkf = ("Kentucky PSC case page", "https://psc.ky.gov/Case/ViewCaseFilings/2026-00337")
_lkq = lambda utility, service, rev, bill: dict(
    state="KY", utility=utility, holding="PPL Corp.", service=service, docket="2026-00337", filed="2026-12-30", req_rev=rev, req_roe=10.5,
    due_basis="company request", due="2027-08-01",
    due_note="Estimate: the companies expect a six-month suspension and ask for new rates from Aug 1, 2027",
    notes=bill + " Asks for a 53% equity share and rates based on forecast costs for the 12 months ending July 31, 2028. One joint case covers LG&E electric, LG&E gas and KU electric.",
    src=_lka[0], url=_lka[1], fsrc=dict(filed=_lkf, due=_lkn, notes=_lkr),
    events=[_ev("2027-08-01", "rates", "New rates proposed to start", *_lkn)],
    sched_note="The commission has not published a schedule yet.")
_P18 = [
    _lkq("Kentucky Utilities", "Electric", 210.38, "A 9.42% rise in revenue. A typical home using 1,096 kWh would pay about $14.62 more a month."),
    _lkq("Louisville Gas and Electric", "Electric", 107.44, "A 7.18% rise in revenue. A typical home using 871 kWh would pay about $8.85 more a month."),
    _lkq("Louisville Gas and Electric (gas)", "Gas", 39.96, "An 8.24% rise in revenue. A typical home using 51 Ccf would pay about $7.18 more a month."),
]
for _c in _P18:
    assert not [c for c in CAL if (c["state"], c["utility"], c["service"]) == (_c["state"], _c["utility"], _c["service"])], _c["utility"]
    _c["sched_checked"] = "2026-12-31"
CAL += _P18
