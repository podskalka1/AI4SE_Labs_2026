"""Generate cached MiniLM embeddings for chunks.json.

Install dependencies with: python -m pip install sentence-transformers numpy
The first generation downloads the model. Later generation can use its local cache.
Run with --help for paths, model revision, and forced regeneration options.

Example: python generate_embeddings.py --revision main
Use a model commit hash for reproducible generation. Cached vectors are reused
for matching model settings and input hashes. With the moving 'main' revision,
use --force to explicitly refresh the model results. Storage contains the full
original chunks, normalized 384-value vectors, and generation settings.
"""

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import sys
import tempfile


MODEL = "sentence-transformers/all-MiniLM-L6-v2"
DIMENSION = 384
REPRESENTATION_VERSION = 1


def digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def represent(chunk):
    """Use the combined contextual source once, with a small metadata header."""
    return "\n".join([
        f"File: {chunk['source_file']}",
        f"Symbols: {', '.join(chunk['symbols'])}",
        f"Class: {chunk.get('parent_class') or ''}",
        "",
        chunk["text"],
    ])


def valid_vector(vector):
    if not isinstance(vector, list) or len(vector) != DIMENSION:
        return False
    if any(isinstance(value, bool) or not isinstance(value, (int, float))
           or not math.isfinite(value) for value in vector):
        return False
    return abs(sum(value * value for value in vector) - 1.0) < 0.001


def load_chunks(path):
    chunks = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(chunks, list) or not chunks:
        raise ValueError("Input must contain a nonempty JSON array of chunks")
    identifiers = set()
    for chunk in chunks:
        if not isinstance(chunk, dict):
            raise ValueError("Each chunk must be a JSON object")
        for key in ("identifier", "source_file", "code", "text"):
            if not isinstance(chunk.get(key), str) or not chunk[key].strip():
                raise ValueError(f"Chunk requires a nonempty {key} string")
        if not isinstance(chunk.get("symbols"), list) or any(
                not isinstance(symbol, str) for symbol in chunk["symbols"]):
            raise ValueError("Chunk symbols must be a list of strings")
        if chunk["identifier"] in identifiers:
            raise ValueError(f"Duplicate chunk identifier: {chunk['identifier']}")
        identifiers.add(chunk["identifier"])
    return chunks


def load_cache(path, settings):
    if not path.exists():
        return {}, None
    try:
        stored = json.loads(path.read_text(encoding="utf-8"))
        if stored.get("settings") != settings:
            return {}, None
        records = stored["records"]
        if not isinstance(records, list):
            raise ValueError("Cache records must be an array")
        cache = {}
        for record in records:
            if not isinstance(record, dict):
                continue
            chunk = record.get("chunk")
            if not isinstance(chunk, dict):
                continue
            expected = digest(represent(chunk))
            if record.get("input_sha256") == expected and valid_vector(record.get("embedding")):
                cache[expected] = record["embedding"]
        return cache, stored
    except (ValueError, KeyError, TypeError, AttributeError) as error:
        print(f"Ignoring invalid cache: {error}", file=sys.stderr)
        return {}, None


def embed_inputs(inputs, revision, batch_size):
    try:
        import numpy as np
        import torch
        from sentence_transformers import SentenceTransformer
    except ImportError as error:
        raise RuntimeError(
            f"Dependency import failed: {error}. "
            "Install dependencies with: python -m pip install sentence-transformers numpy"
        ) from error
    model = SentenceTransformer(MODEL, revision=revision, device="cpu")
    tokenizer = model.tokenizer
    capacity = model.max_seq_length - tokenizer.num_special_tokens_to_add(pair=False)
    if capacity <= 0 or model.get_sentence_embedding_dimension() != DIMENSION:
        raise ValueError("Unexpected model context limit or embedding dimension")
    if tokenizer.cls_token_id is None or tokenizer.sep_token_id is None:
        raise ValueError("The MiniLM BERT tokenizer requires CLS and SEP tokens")
    vectors = {}
    for index, (input_hash, text) in enumerate(inputs.items(), 1):
        tokens = tokenizer.encode(text, add_special_tokens=False, truncation=False, verbose=False)
        # Feed token IDs directly to avoid re-tokenization changing window lengths.
        windows = [tokens[offset:offset + capacity] for offset in range(0, len(tokens), capacity)]
        weighted_sum = np.zeros(DIMENSION, dtype=np.float64)
        for offset in range(0, len(windows), batch_size):
            batch = windows[offset:offset + batch_size]
            features = tokenizer.pad(
                [{"input_ids": [tokenizer.cls_token_id] + window + [tokenizer.sep_token_id],
                  "attention_mask": [1] * (len(window) + 2),
                  "token_type_ids": [0] * (len(window) + 2)}
                 for window in batch], padding=True, return_tensors="pt")
            with torch.inference_mode():
                embeddings = model(features)["sentence_embedding"].cpu().numpy()
            weighted_sum += (embeddings * np.array([len(window) for window in batch])[:, None]).sum(axis=0)
        norm = np.linalg.norm(weighted_sum)
        if not np.isfinite(norm) or norm == 0:
            raise ValueError(f"Invalid embedding for input {input_hash}")
        vector = (weighted_sum / norm).tolist()
        if not valid_vector(vector):
            raise ValueError("Model produced an invalid vector")
        vectors[input_hash] = vector
        print(f"Embedded {index}/{len(inputs)} changed inputs", flush=True)
    return vectors


def write_json(path, payload):
    """Replace storage atomically after successful generation."""
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         suffix=".tmp", delete=False) as handle:
            temporary = Path(handle.name)
            json.dump(payload, handle, indent=2, ensure_ascii=False, allow_nan=False)
            handle.write("\n")
        os.replace(temporary, path)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


def main():
    directory = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=directory / "chunks.json")
    parser.add_argument("--output", type=Path, default=directory / "chunk_embeddings.json")
    parser.add_argument("--revision", default="main", help="Model revision, preferably a commit hash")
    parser.add_argument("--batch-size", type=int, default=16)
    parser.add_argument("--force", action="store_true", help="Regenerate all embeddings")
    args = parser.parse_args()
    if args.batch_size <= 0:
        parser.error("Batch size must be positive")
    if args.input.resolve() == args.output.resolve():
        parser.error("Input and output must use different paths")
    settings = {"model": MODEL, "revision": args.revision, "dimension": DIMENSION,
                "representation_version": REPRESENTATION_VERSION,
                "pooling": "token-count-weighted window mean, L2 normalized"}
    try:
        chunks = load_chunks(args.input)
        cache, previous = ({}, None) if args.force else load_cache(args.output, settings)
        inputs = {digest(represent(chunk)): represent(chunk) for chunk in chunks}
        missing = {key: value for key, value in inputs.items() if key not in cache}
        if missing:
            cache.update(embed_inputs(missing, args.revision, args.batch_size))
        payload = {"settings": settings, "input_sha256": digest(args.input.read_text(encoding="utf-8")),
                   "records": [{"chunk": chunk, "input_sha256": digest(represent(chunk)),
                                "embedding": cache[digest(represent(chunk))]} for chunk in chunks]}
        if payload != previous:
            write_json(args.output, payload)
        print(f"Stored {len(chunks)} chunk-embedding pairs ({DIMENSION} dimensions) in {args.output}. "
              f"Generated {len(missing)}, reused {len(inputs) - len(missing)} unique inputs.")
        return 0
    except (OSError, ValueError, RuntimeError, TypeError, AttributeError) as error:
        print(f"Embedding generation failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
