# Task 3 Report

The implementation uses `sentence-transformers/all-MiniLM-L6-v2` locally on CPU. Each embedding input combines the file path, symbols, parent class, and existing contextual source text. This retains code and structural information without repeating the combined source field.

Long inputs are divided into tokenizer-sized windows. Window embeddings are averaged using token-count weights, then normalized into one 384-dimensional vector. `chunk_embeddings.json` stores model settings, input hashes, and records containing each complete original chunk alongside its embedding.

All 95 chunks were successfully embedded. Executed validation confirmed exact chunk associations, consistent dimensions, finite numerical values, unit norms, and successful JSON reload. A separate execution reused all 95 cached embeddings. Matrix dot products were checked for Task 4 compatibility.

This approach avoids API charges and separate database infrastructure. Limitations include dependency and model downloads, general-purpose code representation, information loss through window averaging, and a moving default model revision. Retrieval relevance remains unevaluated.
