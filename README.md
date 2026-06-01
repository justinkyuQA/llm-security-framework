# LLMSEC

A modular framework for evaluating LLM outputs through risk scoring, plugin-based analysis, benchmarking, and experiment tracking.

---

## Overview

LLMSEC is a local evaluation framework designed to:

- Analyze LLM-generated or user-provided text
- Apply rule-based and plugin-based risk detection
- Score outputs based on safety heuristics
- Run batch evaluations over datasets
- Track experiments and generate reports

---

## Core Concepts

### Analysis Pipeline
Input → Intent Analysis → Plugin Detection → Risk Scoring → Aggregation → Reporting

### Output Types
- Risk score (0.0–1.0)
- Severity classification
- Plugin-based flags
- Structured experiment logs

---

## CLI Usage

```bash
llmsec eval dataset.txt
llmsec benchmark dataset.txt
llmsec doctor
llmsec spec
