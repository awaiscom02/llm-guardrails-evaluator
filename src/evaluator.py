from src.checks import check_output


def evaluate_outputs(rows):
    items = [check_output(row) for row in rows]
    passed = sum(1 for item in items if item["passed"])
    needs_review = len(items) - passed

    return {
        "summary": {
            "total": len(items),
            "passed": passed,
            "needs_review": needs_review,
        },
        "items": items,
    }

