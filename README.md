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
## Modules

### v1.0 Stable Release
- LLMSEC Engine (core evaluation system)
- Exporter (Obsidian / markdown output system)

### Planned (v1.1)
- Prompt Injection Suite (security / adversarial testing module)
