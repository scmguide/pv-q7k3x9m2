# Landed Cost, Bangladesh sample calculation (default inputs)

All rates below are the calculator's DEFAULT, user-editable inputs. They are placeholders for a sample, NOT officially verified rates. Check each against the National Board of Revenue / Bangladesh Customs tariff for the actual HS code before relying on a result.

## Inputs (defaults)
Incoterm FOB, sea FCL, 1 x container. 1,000 units x USD 5.00. Freight USD 2,500. Insurance 0.3%. Customs duty (CD) 10%. Regulatory duty (RD) 0%. Supplementary duty (SD) 0%. VAT 15%. AIT 5%. Port/terminal/D-O 300. C&F broker 150. Inland 400. Other 0.

## Steps
| # | Line | Formula | Amount (USD) |
|---|---|---|---|
| 1 | Goods | 1,000 x 5.00 | 5,000.00 |
| 2 | Origin charges | FOB = inside price (seller) | 0.00 |
| 3 | Main freight | 1 x 2,500 (buyer pays under FOB) | 2,500.00 |
| 4 | Insurance | (5,000 + 0 + 2,500) x 0.3% | 22.50 |
| 5 | Customs value (CIF basis) | 1+2+3+4 | 7,522.50 |
| 6 | Customs duty | 7,522.50 x 10% | 752.25 |
| 7 | RD | 7,522.50 x 0% | 0.00 |
| 8 | SD | (7,522.50 + 752.25 + 0) x 0% | 0.00 |
| 9 | VAT base | CV + CD + RD + SD = 7,522.50 + 752.25 | 8,274.75 |
| 10 | VAT | 8,274.75 x 15% = 1,241.2125 | 1,241.21 |
| 11 | AIT | 7,522.50 x 5% = 376.125 | 376.13 |
| 12 | Port/terminal/D-O | user estimate | 300.00 |
| 13 | Broker | user estimate | 150.00 |
| 14 | Inland | user estimate | 400.00 |
| | **Total landed cost** | 5,000 + 2,500 + 22.50 + 752.25 + 1,241.21 + 376.13 + 300 + 150 + 400 | **10,742.09** |

Independent check (hand calculation, separate from the tool code): 7,500 + 22.50 = 7,522.50; + 752.25 = 8,274.75; + 1,241.21 = 9,515.96; + 376.13 = 9,892.09; + 850 = 10,742.09. Matches the tool output. Unit landed cost = 10,742.09 / 1,000 = 10.74 per unit.

Rounding: each line is rounded to 2 decimals, then summed.

## Not modelled (be explicit)
- Exchange rate: values stay in one currency; Bangladesh customs uses its own notified BDT rate for assessment, not applied here.
- Advance Tax (AT, on the assessable value) and the exact AIT base: here AIT is applied on customs value only, which may differ from the official base. Unverified.
- Landing charge (1% add-on to CIF in assessment), if applicable, and other levies/surcharges, port dues, scanning, DEMURRAGE: not modelled (Other field is user-entered).
- Tariff values (minimum/reference values), exemptions, bonded warehouse/export-oriented schemes, FTA/preferential rates, anti-dumping, license/permit costs.
- Duty/VAT rates by HS code: not looked up. The user types them.
- Whether the "cascade" order matches NBR's current assessment order has not been verified by us from an official calculation source. The tool's note labels it a commonly used estimation method.

Conclusion: usable as a planning estimate, not a customs assessment.
