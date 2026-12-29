"""Check text/annotation consistency, NOT semantic equivalence or authorisation."""
import json
import sys
from pathlib import Path

REASONS = {"typo", "clarity", "fact", "logic", "compliance", "user_request"}
EXCEPTIONS = {"fact", "logic", "compliance", "user_request", "inapplicable"}

def _span(text, item, label, errors, *, empty=False):
    if not isinstance(item, dict):
        errors.append(label + ": missing span")
        return None
    s, e, excerpt = item.get("start"), item.get("end"), item.get("text")
    if (type(s) is not int or type(e) is not int or not 0 <= s <= e <= len(text)
            or (s == e and not empty)):
        errors.append(label + ": invalid span")
        return None
    if excerpt != text[s:e]:
        errors.append(label + ": excerpt differs from actual text")
    if not empty and not text[s:e].strip():
        errors.append(label + ": blank span")
    return s, e

def _coverage(text, spans, label, errors, *, ordered=False):
    if ordered and spans != sorted(spans):
        errors.append(label + ": reordered spans")
    cursor = 0
    for s, e in sorted(spans):
        if s < cursor:
            errors.append(label + ": overlapping spans")
        elif text[cursor:s].strip():
            errors.append(label + ": uncovered text")
        cursor = max(cursor, e)
    if text[cursor:].strip():
        errors.append(label + ": uncovered tail")

def _basis(item, choices):
    return item.get("reason") in choices and isinstance(item.get("basis"), str) and bool(item["basis"].strip())

def check_mapping(case):
    errors = []
    source, draft = case["source"], case["draft"]
    expected, actual = case["expected"], case["actual"]
    if not expected or not actual:
        return ["empty mapping"]
    ids = [x["id"] for x in expected]
    seen = [x["id"] for x in actual]
    if len(ids) != len(set(ids)) or len(seen) != len(set(seen)):
        errors.append("duplicate node IDs")
    if ids != seen:
        errors.append("function order/coverage mismatch")
    source_spans, draft_spans = [], []
    for item in expected:
        label = str(item["id"])
        span = _span(source, item.get("source"), label + " source", errors)
        if span is not None:
            source_spans.append(span)
        if not str(item.get("function", "")).strip():
            errors.append(label + ": missing function")
    for item in actual:
        label = str(item["id"])
        status = item.get("status")
        if status == "exception":
            if not _basis(item, EXCEPTIONS):
                errors.append(label + ": exception missing reason/basis")
            if item.get("draft") is None:
                continue
        elif status != "covered":
            errors.append(label + ": unresolved status")
        if not isinstance(item.get("review"), str) or not item["review"].strip():
            errors.append(label + ": missing independent review note")
        span = _span(draft, item.get("draft"), label + " draft", errors)
        if span is not None:
            draft_spans.append(span)
    if draft_spans != sorted(draft_spans):
        errors.append("draft: reordered spans")
    for item in case.get("extras", []):
        if not _basis(item, EXCEPTIONS):
            errors.append("extra: missing reason/basis")
        span = _span(draft, item.get("draft"), "extra draft", errors)
        if span is not None:
            draft_spans.append(span)
    _coverage(source, source_spans, "source", errors, ordered=True)
    _coverage(draft, draft_spans, "draft", errors)
    return errors

def check_edit(case):
    errors = []
    original, revised = case["original"], case["revised"]
    scopes = []
    for item in case["scopes"]:
        s, e = item.get("start"), item.get("end")
        if type(s) is not int or type(e) is not int or not 0 <= s <= e <= len(original):
            errors.append("invalid authorised scope")
        elif not isinstance(item.get("basis"), str) or not item["basis"].strip():
            errors.append("scope missing authorisation basis")
        else:
            scopes.append((s, e))
    cursor, previous_start, parts = 0, -1, []
    for i, item in enumerate(case["edits"]):
        label = f"edit {i+1}"
        span = _span(original, item.get("before"), label, errors, empty=True)
        if span is None:
            continue
        s, e = span
        replacement = item.get("after")
        if not isinstance(replacement, str):
            errors.append(label + ": missing replacement")
            continue
        if s < cursor or s == previous_start:
            errors.append(label + ": overlapping/reordered edit")
            continue
        if not any(a <= s <= e <= b for a, b in scopes):
            errors.append(label + ": outside authorised scope")
        if not _basis(item, REASONS):
            errors.append(label + ": missing necessary reason/basis")
        if replacement == original[s:e]:
            errors.append(label + ": no-op change")
        parts += [original[cursor:s], replacement]
        cursor, previous_start = e, s
    parts.append(original[cursor:])
    if "".join(parts) != revised:
        errors.append("actual revised text differs from recorded edits")
    return errors

def check(case):
    try:
        if case.get("mode") == "mapping":
            return check_mapping(case)
        if case.get("mode") == "edit":
            return check_edit(case)
        return ["unknown mode"]
    except (KeyError, TypeError, AttributeError, ValueError) as err:
        return ["invalid record: " + str(err)]

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: check_fidelity.py <record.json>")
    try:
        record = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    except (OSError, ValueError) as err:
        sys.exit("Invalid record: " + str(err))
    errors = check(record)
    print("PASS (text/record consistency only)" if not errors else "FAIL: " + "; ".join(errors))
    sys.exit(bool(errors))
