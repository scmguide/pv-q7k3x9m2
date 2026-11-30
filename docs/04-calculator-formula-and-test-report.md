# Calculator formulas, assumptions and test report (preview build)

Tests: `tests/calc.test.js` (drives the real UI, 22 checks, all PASS) and `tests/hs-data.test.js` (7 checks, all PASS). Expected values were worked out by hand, separate from the code.

## CBM & Container Fill
- Formula: CBM per carton = L x W x H (cm) / 1,000,000. Total CBM = per carton x cartons (cartons rounded up). Gross kg = kg per carton x cartons.
- Volumetric weight: air = L x W x H / 6000 x cartons; courier = /5000. Air chargeable = max(gross, air volumetric).
- Container capacity used for fill: 20ft ~28, 40ft ~58, 40HC ~68 CBM (typical usable, not the internal volume). Needs = ceil(CBM / capacity).
- Units: cm, kg, m3. Not modelled: pallets, stacking limits, weight limits per container, carton rotation/packing efficiency, unit selector (inch/lb) NOT built yet.
- Tests: 100 x 50x40x30 x 12 kg = 6.000 CBM, vol air 1000 kg, chargeable 1200 kg. PASS. 250 x 60x40x35 x 8 kg = 21.000 CBM, vol air 3500 kg. PASS.

## Demurrage & Detention
- Formula: days over = used - free (both rounded up, min 0). Tier 1 days = min(over, N1); tier 2 days = min(over - N1, N2); tier 3 = remainder. Total = (T1 x r1 + T2 x r2 + T3 x r3) x containers.
- Defaults (example tariff, NOT a real line's tariff): free 7, used 12, tier1 5 days @20, tier2 10 days @40, tier3 @80.
- Not modelled: how a line counts the first day, weekends/holidays, demurrage vs detention being separate clocks (user must run it twice), combined tariffs, currency.
- Fix made: tier labels were ambiguous ("up to N days over"); now "number of days (first days over free time / the next days)".
- Tests: default 12 used -> 5 over -> 100 PASS. 30 days, 2 containers -> over 23 = 100+400+640 = 1,140 x2 = 2,280 PASS. 6 days -> within free time PASS.

## Incoterms 2020
- Data: 11 terms (EXW, FCA, FAS, FOB, CFR, CIF, CPT, CIP, DAP, DPU, DDP), matrix of export clearance / main freight / insurance / import duty by seller or buyer. I reviewed the matrix against the ICC 2020 rules from my own knowledge, not by reading the paid ICC text, which is copyrighted; it is original wording. Treat as a guide, the contract wording governs.
- Tests: all 11 listed, 2010-only DDU absent. PASS. Row-by-row matrix values NOT automatically tested.
- Not modelled: exact risk-transfer point wording, loading/unloading allocations, security clearance, sea-only restriction on FAS/FOB/CFR/CIF is described in text only.

## HS Guide
- Data: HS 2022 nomenclature, 5,613 six-digit subheadings, from the datasets/harmonized-system extraction (ODC-PDDL-1.0, public domain). Tariff rates are not included, by design; official tariff links per country.
- Tests: 6 well-known subheadings exist with expected descriptions (8471.30, 6109.10, 0901.21, 1006.30, 8703.23, 3004.90); count in range. PASS. Search ranking quality NOT tested. HS 2022 is not necessarily the current edition (HS 2027 changes are pending) and national 8-10 digit codes are not covered.

## Landed Cost
See 03-landed-cost-bangladesh-sample.md: default total 10,742.09 hand-checked; test PASS (UI shows 10,742.09). Rates are user-entered defaults, not officially verified.

## Still not verified
Landed cost for MY/EU/IN/US presets, Compare Modes, LC cost, reorder point, customs value. Currency conversion not built.
