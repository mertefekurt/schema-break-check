from __future__ import annotations

from schema_break_check.models import Rule

PROJECT_NAME = 'schema-break-check'
DESCRIPTION = 'Detect breaking changes in API and JSON schema diffs.'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "service", "dataset", "route", "metric", "field", "path")
HIGH_SAMPLE = (
                  'Removed required field customer_id from the response schema and changed '
                  'enum values.'
              )
MEDIUM_SAMPLE = '\\b(enum|allowed values).{0,40}(changed|removed|renamed)\\b'
CLEAN_SAMPLE = 'Added optional field display_name to the response schema.'

RULES = (
    Rule(
        code='removed-required-field',
        severity='high',
        pattern='\\b(removed|delete|drop).{0,40}(required|field|property)\\b',
        message='a required field appears to be removed',
        recommendation='Confirm backward compatibility or publish a versioned API change.',
    ),
    Rule(
        code='enum-contract-change',
        severity='medium',
        pattern='\\b(enum|allowed values).{0,40}(changed|removed|renamed)\\b',
        message='enum values appear to change',
        recommendation='Check downstream parsers and update contract tests.',
    ),
    Rule(
        code='strict-additional-properties',
        severity='low',
        pattern='additionalProperties\\s*[:=]\\s*false',
        message='strict additionalProperties may reject clients',
        recommendation='Verify examples and generated clients still serialize correctly.',
    ),
)
