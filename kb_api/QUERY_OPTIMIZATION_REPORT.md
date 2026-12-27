# Query Optimization Report (Week 2)

## Overview

This report compares the SQL query count of two Django views in `documents/views.py` that render the same list of 50 `Document` records along with each document's:
- `author` (`ForeignKey` to `User`)
- `category` (`ForeignKey` to `Category`)
- `tags` (`ManyToManyField` to `Tag`)

## Results Comparison

| Implementation | Query Count (for 50 documents) |
| --- | --- |
| Without optimization (`document_list_unoptimized`) | *Run after seeding to record exact count (expected: ~151 queries)* |
| With optimization (`document_list_optimized`) | *Run after seeding to record exact count (expected: 2 queries)* |

## Why the Number of Queries Changed

### 1. Without Optimization (The N+1 Query Problem)
In `document_list_unoptimized`:
1. `Document.objects.all()[:50]` executes **1 query** to fetch the 50 documents.
2. For **each** of the 50 documents:
   - Accessing `doc.author.username` triggers **1 query** (50 queries total).
   - Accessing `doc.category.name` triggers **1 query** when `category` is present (up to 50 queries total).
   - Accessing `doc.tags.all()` triggers **1 query** (50 queries total).

Total = `1 + 50 + 50 + 50 = 151` SQL queries for just 50 documents. As the number of documents grows, the query count scales linearly (`O(N)`).

### 2. With Optimization (`select_related()` and `prefetch_related()`)
In `document_list_optimized`:
```python
Document.objects.select_related("author", "category").prefetch_related("tags").all()[:50]
```
1. `select_related("author", "category")` performs an **SQL `INNER JOIN` / `LEFT OUTER JOIN`** in the initial query, fetching `Document`, `User`, and `Category` columns together in **1 query**.
2. `prefetch_related("tags")` executes **1 additional query** using `WHERE document_id IN (...)` to fetch all tags for the 50 documents and maps them in Python memory.

Total = **2 SQL queries** regardless of whether we display 50 or 500 documents (`O(1)`).
