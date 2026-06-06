import argparse
import json
from pathlib import Path

from src.evaluator import evaluate_outputs


def parse_args():
    parser = argparse.ArgumentParser(description="Evaluate LLM outputs with simple guardrails.")
    parser.add_argument("--input", required=True, help="Path to JSON file with outputs")
    parser.add_argument("--output", default="outputs/guardrail_report.json")
    return parser.parse_args()


def main():
    args = parse_args()
    rows = json.loads(Path(args.input).read_text(encoding="utf-8"))
    report = evaluate_outputs(rows)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(f"Checked {len(report['items'])} outputs")
    print(f"Passed: {report['summary']['passed']}")
    print(f"Needs review: {report['summary']['needs_review']}")
    print(f"Report saved to {output_path}")


if __name__ == "__main__":
    main()

