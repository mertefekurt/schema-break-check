# Schema Break Check

Detect breaking changes in API and JSON schema diffs. In practice it is a narrow guardrail for records, samples, schemas, consent, and privacy review: one command, a concrete report, and very little ceremony.

<img src="assets/readme-cover.svg" alt="Schema Break Check cover" width="100%" />

## Review checklist

- [ ] a required field appears to be removed (`removed-required-field`, high)
- [ ] enum values appear to change (`enum-contract-change`, medium)
- [ ] strict additionalProperties may reject clients (`strict-additional-properties`, low)

## Command path

```bash
git clone https://github.com/mertefekurt/schema-break-check.git
cd schema-break-check
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
schema-break-check examples/sample.txt
schema-break-check examples/sample.txt --json
```

## Fixture worth keeping

```text

```

## Files I look at first

```text
.github/        CI workflow
examples/       sample inputs
src/            package source
tests/          test coverage
.gitignore      project file
pyproject.toml  package metadata
```
