"""Package entry points for schema-break-check."""

from schema_break_check.core import audit_records, read_records
from schema_break_check.models import AuditReport, Finding, Rule

__all__ = ["AuditReport", "Finding", "Rule", "audit_records", "read_records"]
__version__ = "0.1.0"
