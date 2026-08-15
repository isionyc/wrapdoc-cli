# wrapdoc-cli

wrapdoc-cli rewraps markdown paragraphs to a fixed column width and leaves
fenced code blocks exactly as they were.

```
PYTHONPATH=src python -m wrapdoc notes.md --width 88
```

Use `--check` in a hook or CI step to fail when a file is not wrapped yet,
and `--in-place` to rewrite the file instead of printing it.

Run the tests with `python -m unittest discover -s tests`.
