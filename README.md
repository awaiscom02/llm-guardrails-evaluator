# LLM Guardrails Evaluator

A small Python project for checking LLM outputs for common safety and quality issues.

This is not a complete safety system. It is a university-level project that shows how basic automated checks can be organized before outputs are shown to users.

## Checks Included

- possible personal information
- empty or very short answers
- uncertain language
- blocked keywords
- missing citation marker when the task asks for sources

## Why This Project

Companies using LLMs care about evaluation, safety, and reliability. This project shows the basic idea of checking outputs and producing a readable report.

## Run

```bash
python main.py --input data/sample_outputs.json
```

The report is saved to:

```text
outputs/guardrail_report.json
```

## What I Practiced

- LLM output evaluation
- rule-based safety checks
- JSON reporting
- writing explainable validation logic

