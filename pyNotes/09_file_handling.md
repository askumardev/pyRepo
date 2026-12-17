# 9. File Handling

## Concepts

- Text and binary modes
- `open()`, `read()`, `readline()`, `readlines()`
- `write()` and `append()`
- Context managers
- `pathlib.Path`
- CSV, JSON, XML, and YAML
- Encoding and file exceptions

## Example

```python
from pathlib import Path

path = Path("notes.txt")
path.write_text("Hello Python", encoding="utf-8")
print(path.read_text(encoding="utf-8"))
```

## Practice

- Notes application
- CSV import/export
- JSON configuration
- PDF or text file merging
