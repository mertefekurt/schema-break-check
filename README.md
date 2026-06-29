# schema-break-check

`schema-break-check` is a small local CLI that detect breaking changes in API and JSON schema diffs.

## Why it is useful

Schema changes can break clients before tests notice. This CLI gives release reviewers a deterministic pass over schema diffs and migration notes.

## Key features

- reads text, JSON, JSONL, or CSV inputs
- returns Markdown or JSON reports
- supports severity-based CI exit codes
- keeps all checks deterministic and offline
- includes focused rules for this project:
- `removed-required-field`: a required field appears to be removed
- `enum-contract-change`: enum values appear to change
- `strict-additional-properties`: strict additionalProperties may reject clients

## Installation

```bash
python -m pip install -e ".[dev]"
```

## Usage

```bash
schema-break-check examples/sample.txt
schema-break-check examples/sample.txt --json
schema-break-check path/to/input.txt --fail-on medium --out report.md
python -m schema_break_check --help
```

Example input:

```text
Removed required field customer_id from the response schema and changed enum values.
```

## CLI options

```text
schema-break-check INPUT [--format auto|text|jsonl|csv|json] [--json]
             [--fail-on low|medium|high] [--out PATH]
```

`INPUT` is any schema diff or schema notes. The tool exits with code `2` when findings meet the selected
threshold, which makes it easy to use in GitHub Actions or release checks.

## Workflow

```mermaid
flowchart LR
    A[input file] --> B[format reader]
    B --> C[project-specific rules]
    C --> D[risk score]
    D --> E[Markdown or JSON report]
```

## Tests

```bash
ruff check .
pytest
python -m schema_break_check --help
```

## License

MIT
