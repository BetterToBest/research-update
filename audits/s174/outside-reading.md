# Outside reading of the report (Jan 2, 2027)

A reading by a language model from another maker, on NVIDIA's free catalogue (nemotron-3-ultra). It was sent the plan, the report as first pushed, every row and the run script. It is a reading, not an economist's review. The reply is word for word and stops where its length limit cut it. What was done about it is in the report's last section.

---

**1. Figures in the report that do not match the rows**  
- “Present rules, reserves earn interest … 29% (26-31)” — row `1 / present+interest / level / calm / 7c` shows 28% (26-31).  
- “New rules, 12 months kept … 2% (1-3)” — row `1 / C12 / level / calm / 7c` shows 2% (1-2).  
- “Present rules, reserves earn interest … 49% (47-52)” — row `1 / present+interest / level / down / 7c` shows 49% (46-52).  
- “New rules, 12 months kept … 7% (5-8)” — row `1 / C12 / level / down / 7c` shows 6% (5-8).  
- “New rules, 9 months kept (3 operating, 6 repair) … 17% (15-19)” — row `1 / C9-thin / outgrow / down / 7c` shows 17% (14-19).  
- “Present rules … 99% (99-100)” — row `1 / present / outgrow / calm / 7c` shows 99% (98-100).  
- “Present rules, reserves earn interest … 49% (47-52)” — row `1 / present+interest / outgrow / calm / 7c` shows 49% (46-52).  
- “New rules, 9 months kept (3 operating, 6 repair) … 1% (0-1)” — row `1 / C9-thin / level / calm / 7c` shows 0% (0-1).  

**2. Claims that go further than the rows or the plan’s decision rules allow**  
- “The first two columns show where the share of late trusts crosses 10%.” (Factor table introduction) — Plan rule 6 requires *two* parts for the first answer: the crossing point *and* the nearest tested level whose whole interval is on the far side. The report omits the second part for every factor.  
- “The version to suggest keeps 9 months of costs in reserve … and it meets the reserve floor that state housing agencies recommend.” — The floor is 4–6 months of operating expenses plus debt service and replacement reserve; the charter meets it with a 6‑month operating reserve, but the sentence could be read as saying the total 9‑month reserve is the floor.  

**3. Preregistered outcomes left out of the report narrative**  
- Vested leavers paid late or short (secondary outcome) — not shown in any report table.  
- Cash per leaver (secondary outcome) — not shown.  
- For each factor in Block 5, the nearest tested level whose whole interval is on the far side of 10% (the second half of rule 6’s first answer) — not reported.  

**4. Design choices that favour the trust over the rental or hide a cost**  
- None. Block 2 uses identical reserve rules for trust and rental; the trust’s credit (7 % of income) and the rental’s fixed deposit ($45) are the policy differences the plan intends to compare. The `fund_backs` switch corrects a known unfairness to Rental 1.  

**5. Sentences a general reader would misread**  
- “The better money rules hold up. With the same total public money, they cut the share of trusts that ever pay a leaver late or short from 69% to 1%, and from 84% to 3% with downturns, when payments and costs stay level.” — The charter’s four changes include “reserves earn 2 % above inflation”; the report later admits “The result leans on interest,” but the opening sentence presents the whole package as “better money rules” without flagging the interest dependence.  
- “The version to suggest keeps 9 months of costs in reserve … and it meets the reserve floor that state housing agencies recommend.” — As noted above, the floor is 4–6 months; the charter meets it via a 6‑month operating reserve, but the phrasing may leave the impression that 9
