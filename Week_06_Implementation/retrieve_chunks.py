"""Retrieve chunks by cosine similarity using Task 3's existing storage.

Examples:
    python retrieve_chunks.py --task "Fix inventory reservations" -n 3
    python retrieve_chunks.py --embedding query_embedding.json -n 3

The embedding file must contain a JSON array of numbers. Text queries use the
same dependencies, model revision, token windows, and pooling as Task 3.
Results are printed as JSON containing each full chunk and its similarity.
"""

import argparse
from contextlib import redirect_stdout
import json
from pathlib import Path
import sys

import numpy as np

from generate_embeddings import (
    DIMENSION, MODEL, REPRESENTATION_VERSION, digest, embed_inputs, represent,
    valid_vector,
)


DEFAULT_STORAGE = Path(__file__).resolve().parent / "chunk_embeddings.json"


def load_storage(path):
    stored = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(stored, dict):
        raise ValueError("Storage must be a JSON object")
    settings = stored.get("settings", {})
    if not isinstance(settings, dict) or settings.get("model") != MODEL or settings.get("dimension") != DIMENSION:
        raise ValueError("Storage uses an incompatible embedding model or dimension")
    if (settings.get("representation_version") != REPRESENTATION_VERSION
            or settings.get("pooling") != "token-count-weighted window mean, L2 normalized"
            or not isinstance(settings.get("revision"), str) or not settings["revision"]):
        raise ValueError("Storage uses incompatible embedding settings")
    records = stored.get("records")
    if not isinstance(records, list):
        raise ValueError("Storage records must be an array")
    identifiers = set()
    for record in records:
        if not isinstance(record, dict) or not valid_vector(record.get("embedding")):
            raise ValueError("Storage contains an invalid embedding")
        chunk = record.get("chunk")
        try:
            identifier = chunk["identifier"]
            if not isinstance(identifier, str) or not identifier or identifier in identifiers:
                raise ValueError("Storage contains an invalid or duplicate chunk identifier")
            if record.get("input_sha256") != digest(represent(chunk)):
                raise ValueError("Stored embedding does not match its chunk input hash")
        except (KeyError, TypeError, AttributeError) as error:
            raise ValueError("Storage contains invalid chunk metadata") from error
        identifiers.add(identifier)
    return stored


def rank_chunks(input_embedding, records, n):
    """Return full chunks and cosine scores, with stable ordering for ties.

    Queries may be unnormalized. Empty, zero, nonfinite, and incorrectly sized
    vectors raise ValueError. n=0 returns no results, and large n is capped.
    """
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError("n must be a nonnegative integer")
    query = np.asarray(input_embedding)
    if query.shape != (DIMENSION,) or query.dtype.kind not in "iuf":
        raise ValueError(f"Input embedding must contain {DIMENSION} real numerical values")
    query = query.astype(np.float64)
    if not np.isfinite(query).all():
        raise ValueError("Input embedding must contain only finite values")
    scale = np.max(np.abs(query))
    if scale == 0:
        raise ValueError("Input embedding must have a nonzero norm")
    # Scale before normalization to handle very large or tiny finite queries.
    query = query / scale
    query /= np.linalg.norm(query)
    if n == 0 or not records:
        return []
    matrix = np.asarray([record["embedding"] for record in records], dtype=np.float64)
    similarities = (matrix @ query) / np.linalg.norm(matrix, axis=1)
    similarities = np.clip(similarities, -1.0, 1.0)
    indices = np.argsort(-similarities, kind="stable")[:n]
    return [{"chunk": records[index]["chunk"], "similarity": float(similarities[index])}
            for index in indices]


def retrieve_chunks(input_embedding, n=5, storage_path=DEFAULT_STORAGE):
    """Retrieve the top n chunks for an embedding from the same model space."""
    return rank_chunks(input_embedding, load_storage(storage_path)["records"], n)


def retrieve_for_task(task, n=5, storage_path=DEFAULT_STORAGE):
    """Embed a coding-task description with Task 3's model, then retrieve chunks."""
    if not isinstance(task, str) or not task.strip():
        raise ValueError("Task description must be a nonempty string")
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError("n must be a nonnegative integer")
    stored = load_storage(storage_path)
    if n == 0 or not stored["records"]:
        return []
    input_hash = digest(task)
    # Keep generation progress out of the JSON result stream.
    with redirect_stdout(sys.stderr):
        vector = embed_inputs({input_hash: task}, stored["settings"]["revision"], 16)[input_hash]
    return rank_chunks(vector, stored["records"], n)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--task", help="Coding-task description to embed")
    source.add_argument("--embedding", type=Path, help="JSON file containing a query vector")
    parser.add_argument("-n", type=int, default=5)
    parser.add_argument("--storage", type=Path, default=DEFAULT_STORAGE)
    args = parser.parse_args()
    try:
        if args.task is not None:
            results = retrieve_for_task(args.task, args.n, args.storage)
        else:
            vector = json.loads(args.embedding.read_text(encoding="utf-8"))
            results = retrieve_chunks(vector, args.n, args.storage)
        print(json.dumps(results, indent=2, ensure_ascii=False, allow_nan=False))
        return 0
    except (OSError, ValueError, RuntimeError, TypeError, AttributeError) as error:
        print(f"Retrieval failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
