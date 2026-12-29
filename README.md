# skills_matching_api
This API uses `SentenceTransformer` model and `CosineSimilarity` to find matching key words between job requirements and applicant's skills but can be used for other programs that need to find similarity between words.

## Update - Lightweight Matching
Replaced `SentenceTransformer` model with a lightweight skill-overlap matcher

**Why?**
The previously used models were demanding more resources from hosting services than a free plan allows.



