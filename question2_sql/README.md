# Question 2 – SQL (Rfam Database)

## Overview
This section answers database-related questions using the public Rfam schema.
The focus is on correct joins, aggregation, and pagination logic.

---

## Assumptions
- "Types" refers to distinct taxonomy entries.
- Wheat species are identified using the genus *Triticum*.
- Longest DNA sequence is determined using the maximum sequence length per group.

---

## Pagination Logic
For part (c), pagination uses:
OFFSET = (page_number - 1) × page_size  
OFFSET = (9 - 1) × 15 = 120
