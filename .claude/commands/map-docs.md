---
name: map-docs
description: Crawl folder, build DOCUMENT_CATALOG.md with classification to 15 buckets.
---
Task: Inventory and classify all files under {{args}}.
Outputs: outputs/DOCUMENT_CATALOG.md (tree + table: path, tenant, category, doc_date, pages, ref_id, confidence)
Rules: preserve relative paths; cite page ranges; flag low-confidence.