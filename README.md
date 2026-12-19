# AI support pricing terms

Which billing terms can a buyer actually verify? This snapshot of [OutcomeTerms’ AI support billing study](https://outcometerms.com/guides/how-to-audit-ai-resolution-billing#disclosure-study) covers 19 support products from 19 vendors. Each product contributes one observation for each question.

| Question | Products with documented terms |
| --- | ---: |
| What triggers a charge? | 17 of 19 |
| Is a reversal or related billing adjustment described? | 6 of 19 |
| Is there a distinct credit or remedy? | 1 of 19 |

The six adjustment records cover different situations, including expiring packs and deductions for a return to the same conversation. They do not all promise a refund. An unresolved field means the reviewed record did not establish the term. Ask for the controlling offer or order form before estimating costs.

## Use the data

- [vendors.csv](vendors.csv) has one row per product. The three field columns retain the original evidence states. The final column lists first-party links separated by a vertical bar.
- [disclosure-study.json](disclosure-study.json) mirrors [the public JSON](https://outcometerms.com/data/v1/disclosure-study.json) byte for byte. Each observation links its statement to dated sources. Count only the state `DOCUMENTED` in each numerator. The denominator stays at 19.
- [source-checks.json](source-checks.json) lists separate checks through December 18, 2026. Automated checks found no change in monitored sections for all cited sources on 14 rows. On five rows, missing or inaccessible checks leave the date blank. The date reflects the oldest of each source’s latest successful checks in the set. It does not certify a vendor agreement or renew the original observation date.

The study was compiled December 3, 2026 from approved observations through August 29, 2026. It describes this sample only. It provides no negotiated prices, buyer quotes or private documents. Vendor documentation remains subject to its own terms.

Run `python3 build.py --check` with Python 3.9 or later to reproduce the 57-field count and verify the checked-in CSV. Run `python3 build.py` to regenerate the CSV locally. Both commands use only the included files and the Python standard library.

[Compare offers](https://outcometerms.com/compare) · [Methodology](https://outcometerms.com/methodology) · [Report a discrepancy](https://outcometerms.com/corrections)
