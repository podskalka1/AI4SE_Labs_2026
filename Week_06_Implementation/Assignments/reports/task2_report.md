# Task 2 Report

The script uses Python's AST to split source and test files into logical units. Small definitions are grouped, while oversized classes are divided between complete methods. Decorators, docstrings, nested functions, and comments are preserved. Module statements remain separate chunks. Imports, constants, class headers, and necessary constructors or fixtures provide shared context without duplicating fixtures already in a chunk's body.

The target is 800 estimated tokens, with a soft maximum of 1,200, balancing context and retrieval precision. Chunks range from 13 to 1,196 estimated tokens, with a median of 512.

`chunks.json` stores 95 chunks from 27 Python files as a JSON array, including code, context, identifiers, paths, symbols, and line ranges. Verification confirmed complete function coverage, accurate locations, nonoverlapping source bodies, and deterministic regeneration.

Limitations include approximate token counts, repeated shared context, Python-only processing, and possible oversized chunks when preserving complete functions. Retrieval quality remains untested.
