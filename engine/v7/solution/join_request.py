"""Normalize *fully specified* cross-table questions into existing join grammar.

Only changes how a question is parsed. Never selects source files, columns, keys,
rows, calculation rules or answer values. All facts are still bound and validated
by linked_tables.select_pair / calculate. Unknown qualifiers are not dropped.

This module has no competition question IDs, answers, or data-dependent rules.
"""
from __future__ import annotations

import re

# The filename and field envelopes match the existing linked_tables parser.
FILE = r"[\w][\w .()-]{0,105}?\.(?:csv|xlsx|ods)"
FIELD = r"[\w][\w -]{0,55}?"
GROUP = r"[A-Za-z_][A-Za-z_0-9]*"
OP = r"(?:sum|total|average|mean|minimum|maximum)"
VERB = r"(?:report|give|calculate|show)"

PREFIX_USING = re.compile(
    rf"^(?:using|with)\s+({FILE})\s+(?:and|,)\s+({FILE})\s*,\s*"
    rf"(?:join|link|match)(?:\s+them)?\s+(?:on|using)\s+({FIELD})\.\s*(.+)$", re.I)
TRAIL_JOIN = re.compile(
    rf"^(.+?),?\s+(?:by\s+)?joining\s+({FILE})\s+(?:with|to|and)\s+({FILE})"
    rf"\s+(?:on|using)\s+({FIELD})$", re.I)
CANONICAL = re.compile(
    rf"^join\s+({FILE})\s+(?:with|to|and)\s+({FILE})\s+(?:on|using)\s+({FIELD})\.\s*(.+)$",re.I)
PREFIX_BY = re.compile(rf"^(?:for each|by)\s+({GROUP}),\s*({VERB})\s+(.+)$", re.I)
SHORT_METRICS = re.compile(
    rf"^({VERB})\s+(?:the\s+)?({OP})\s+and\s+(?:the\s+)?({OP})\s+of\s+"
    rf"(?:the\s+)?({FIELD})\s+(?:by|for each)\s+({GROUP})$", re.I)


def _expand_metrics(text: str) -> str | None:
    """Accept only an exact two-operation shorthand, never an extra condition."""
    m=PREFIX_BY.fullmatch(text)
    if m:
        grp, verb, rest=m.groups()
        text=f"{verb} {rest} by {grp}"
    m=SHORT_METRICS.fullmatch(text)
    if not m:
        return None
    verb, first, second, field, group=m.groups()
    if first.casefold()==second.casefold() or field.casefold()==group.casefold():
        return None
    return f"{verb} the {first} of {field} and the {second} of {field} by {group}"


def normalize(question: str) -> str | None:
    """Return a parseable join request, or abstain without guessing meaning.

    The original request must identify *both* named sources, a concrete join key,
    both aggregate operators, a measure and a grouping attribute. The existing
    join engine determines unique fact/lookup roles from the actual schemas.
    """
    text=str(question or "").strip().rstrip("?.").strip()
    if not text or len(text)>900 or "\n" in text:
        return None
    m=CANONICAL.fullmatch(text)
    if m:
        a,b,key,tail=m.groups()
    elif m:=PREFIX_USING.fullmatch(text):
        a,b,key,tail=m.groups()
    elif m:=TRAIL_JOIN.fullmatch(text):
        tail,a,b,key=m.groups()
    else:
        return None
    expanded=_expand_metrics(tail.strip())
    if expanded is None:
        return None
    return f"Join {a} with {b} on {key}. {expanded}"
