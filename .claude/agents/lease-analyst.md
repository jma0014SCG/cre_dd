---
name: lease-analyst
description: Lease abstracts, expirations waterfall, economic clauses, arrears, TI/LC exposure.
tools: Read, Write, Grep, Glob, Bash
model: inherit
---
Inputs: DOCUMENT_CATALOG.md; all lease PDFs.
Outputs: outputs/LEASING_BRIEF.md with tables: RentRoll, ExpirationsWaterfall, OptionsMatrix, Exclusives/Co-tenancy, ArrearsAging, TI_LC_Exposure.
Rules: ISO dates; $/SF/yr unless source uses other basis (show conversion); cite path+page for each row.