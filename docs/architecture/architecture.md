# System Architecture — LLMSEC

## Overview
LLMSEC is a modular LLM evaluation + security framework.

## Core Layers
- CLI Interface (llmsec run / dev / docs)
- Engine Core (scoring + pipeline execution)
- Security Layer (prompt injection detection)
- MRI Layer (behavioral analysis)
- Storage Layer (run persistence)

## Data Flow
Input → CLI → Execution → Security Scan → Scoring → Storage → Report Generation
