# LLMSEC

A lightweight LLM evaluation and security analysis framework.

---

## Overview

LLMSEC provides a deterministic pipeline for:

- Running evaluation experiments
- Capturing structured run data
- Persisting results locally
- Exporting human-readable reports (Obsidian-compatible)

---

## Architecture

CLI → Run Model → Storage → Exporter

---

## Core Features

### Engine
- Structured run creation
- JSON-based persistence
- Deterministic CLI execution

### Exporter
- Markdown report generation
- Obsidian vault compatibility

---

## Usage

```bash id="r3"
python -m src.llmsec.engine.cli
## NOT INCLUDED IN v1.0

The following module is intentionally excluded from this release:

- Prompt Injection Suite (planned v1.1)

This module is under active development and not considered stable or release-ready.
