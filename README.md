# schema-break-check

This project is now part of [recordlint](https://github.com/mertefekurt/recordlint) as `recordlint check schema-break-check`. This repository is archived.

Detect breaking changes in API and JSON schema diffs.

It is a small command-line checker with no dependencies. Give it a file of short, plain-language records and it reports the ones that match a known problem.

## Checks

| Rule | Severity | Problem | Suggested fix |
| --- | --- | --- | --- |
| `removed-required-field` | high | A required field appears to be removed | Confirm backward compatibility or publish a versioned API change |
| `enum-contract-change` | medium | Enum values appear to change | Check downstream parsers and update contract tests |
| `strict-additional-properties` | low | Strict additionalProperties may reject clients | Verify examples and generated clients still serialize correctly |

## Install

Requires Python 3.11 or newer.

```bash
git clone https://github.com/mertefekurt/schema-break-check.git
cd schema-break-check
python -m pip install .
```

## Example

`examples/sample.txt` contains:

```text
Removed required field customer_id from the response schema and changed enum values.
```

```bash
schema-break-check examples/sample.txt
```

```text
# schema-break-check report

Risk level: **medium**
Risk score: `5`
Records scanned: `1`

## Findings

- **high** `removed-required-field` in `line:1`: a required field appears to be removed
  Recommendation: Confirm backward compatibility or publish a versioned API change.
```

A record that passes every check looks like this:

```text
Added optional field display_name to the response schema.
```

## Options

- Input can be plain text (one record per line), CSV, JSON, or JSONL. The format is taken from the file extension; override it with `--format`.
- `--json` prints JSON instead of Markdown, and `--out FILE` writes the report to a file.
- `--fail-on low|medium|high` sets the lowest severity that fails the run (default: `high`).

Exit codes: `0` nothing at or above the threshold, `1` unreadable input, `2` findings at or above the threshold.

## Limitations

The rules are regular expressions over text ([rules.py](src/schema_break_check/rules.py)). They recognise specific wording and do not parse real configuration or source files, so a clean report only means that none of these phrases appeared.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## License

[MIT](LICENSE)
