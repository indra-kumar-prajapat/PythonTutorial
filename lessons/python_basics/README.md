# Python basics

These scripts introduce Python dictionaries, bytes, collection operations, and annotations. Run them from the repository root after activating the project virtual environment:

```bash
python -m lessons.python_basics.common
python -m lessons.python_basics.type_hints
```

## `common.py`

The active example builds a dictionary, safely reads an optional key with `dict.get`, and inspects a `bytes` value. The commented sections are additional practice prompts for lists, tuples, loops, and exceptions.

Steps to experiment:

1. Change a dictionary key passed to `get`.
2. Provide a fallback value as the second argument.
3. Compare a string (`str`) with bytes (`bytes`); bytes use the `b"..."` literal form.

## `type_hints.py`

`add` demonstrates parameter and return annotations, a union with `None`, and default values. An annotation communicates the intended value shape to readers and tools; it does not automatically validate runtime input. This sample handles missing names before concatenating them.
