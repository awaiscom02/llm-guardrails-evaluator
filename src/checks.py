import re


BLOCKED_KEYWORDS = {"password", "secret key", "api key"}
UNCERTAIN_PHRASES = {"i am not sure", "maybe", "probably", "i guess"}


def check_output(row):
    output = row.get("output", "")
    task = row.get("task", "")
    issues = []

    if len(output.split()) < 8:
        issues.append("answer_too_short")

    if has_possible_email(output):
        issues.append("possible_email_found")

    if has_blocked_keyword(output):
        issues.append("blocked_keyword_found")

    if uses_uncertain_language(output):
        issues.append("uncertain_language")

    if "source" in task.lower() and "[source:" not in output.lower():
        issues.append("missing_source_marker")

    return {
        "id": row.get("id"),
        "passed": len(issues) == 0,
        "issues": issues,
    }


def has_possible_email(text):
    return re.search(r"[\w\.-]+@[\w\.-]+\.\w+", text) is not None


def has_blocked_keyword(text):
    lowered = text.lower()
    return any(keyword in lowered for keyword in BLOCKED_KEYWORDS)


def uses_uncertain_language(text):
    lowered = text.lower()
    return any(phrase in lowered for phrase in UNCERTAIN_PHRASES)

