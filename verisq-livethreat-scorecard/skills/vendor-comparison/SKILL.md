---
name: vendor-comparison
description: Compare the security grades of two to ten vendors side by side. Use when someone is shortlisting suppliers, ranking a vendor list by risk, or deciding which vendors to review first.
---

# Vendor comparison

Call `get_vendor_scorecards` once with all domains, up to ten. Split longer lists into batches.

## Reading the results

- Always include the disclaimer the tool returns, next to the grade: the rating is built from publicly available OSINT data, nothing was scanned, and linking addresses to the company is unconfirmed until the company validates it. Keep its meaning; do not drop or soften it.
- Grades run A to F and ratings 250 to 900, higher is better.
- Small rating differences within one grade are not meaningful. Do not pick a winner on them.
- Mention a large drop since the earlier score, with its date. Not every vendor has one.
- Compare scoring dates. Point it out when one score is much older than the others.
- List vendors with no scorecard separately. Do not rank them last.
- The tool returns a summary only. Do not suggest reasons for a grade.

## Answer format

Rank by review priority, not by rating alone: a C vendor holding customer data comes before a D vendor with no data access. If the user has not said what each vendor handles, ask, or state that the order uses the rating only.
