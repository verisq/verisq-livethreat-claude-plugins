---
name: vendor-grade
description: Look up one vendor's outside-in security grade and rating by domain. Use when someone asks how secure a vendor looks, wants a security rating, or is starting a vendor review.
---

# Vendor grade

Use `get_vendor_scorecards` with the vendor's main domain. If the user gives only a company name and the domain is not certain, ask for it. Never guess between similar domains.

## Scale

Ratings run from 250 to 900, higher is better.

| Grade | Rating |
|---|---|
| A | 740 and above |
| B | 700 to 739 |
| C | 640 to 699 |
| D | 490 to 639 |
| F | Below 490 |

## Reading the result

- Always include the disclaimer the tool returns, next to the grade: the rating is built from publicly available OSINT data, nothing was scanned, and linking addresses to the company is unconfirmed until the company validates it. Keep its meaning; do not drop or soften it.
- Give the grade, rating and scoring date together. Use the label as written, if there is one.
- If the result includes a change, state the points and the start date. Do not guess what caused it. A drop is a reason to ask the vendor, not proof of a problem.
- The tool returns a summary only. Do not suggest reasons for a grade or name specific weaknesses.
- The rating reflects what is visible from the internet. It does not show internal controls, and a low grade does not mean a breach happened.
- "No scorecard on file" says nothing good or bad about the vendor.

## Next step

Match the follow-up to the grade and to what the vendor handles. A scorecard works alongside a questionnaire and evidence review. For a C or below on a vendor holding sensitive data, suggest asking the vendor about its external exposure before approval.
