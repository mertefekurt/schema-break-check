# Schema Break Check

![Schema Break Check cover](assets/readme-cover.svg)

## Where it helps

Schema Break Check is meant for quick pull-request checks around schema hygiene. It favors explicit rules over a bulky dashboard.

| Detail | Value |
| --- | --- |
| Area | data quality |
| Entry | `schema-break-check` |
| Input | plain text |
| Output | terminal findings, optional JSON |

## Inspection line

![Signal map](assets/readme-diagram.svg)

| Signal | Level | What it flags | Fix direction |
| --- | --- | --- | --- |
| `removed-required-field` | high | a required field appears to be removed | Confirm backward compatibility or publish a versioned API change. |
| `enum-contract-change` | medium | enum values appear to change | Check downstream parsers and update contract tests. |
| `strict-additional-properties` | low | strict additionalProperties may reject clients | Verify examples and generated clients still serialize correctly. |

## Try the fixture

```bash
git clone https://github.com/mertefekurt/schema-break-check.git
cd schema-break-check
python -m pip install -e ".[dev]"
schema-break-check examples/sample.txt
```
