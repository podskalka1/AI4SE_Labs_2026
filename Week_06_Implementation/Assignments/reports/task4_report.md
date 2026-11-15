# Task 4 Report

Retrieval calculates cosine similarity as the dot product divided by both vector norms. The query is normalized safely, and NumPy compares it against all stored vectors. Scores are sorted in descending order, with stable ordering for ties, and the first n results are returned. Requests exceeding storage size return all chunks.

Cosine similarity compares vector direction independently of magnitude. Task 4 reuses Task 3's MiniLM embedding helper, model revision, window pooling, validation helpers, and JSON storage. Two coding queries each returned five sorted results with verified metadata and source code. Edge-case checks passed; stored embeddings remained unchanged.
