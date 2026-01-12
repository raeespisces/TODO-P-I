<!-- 
SYNC IMPACT REPORT
Version change: N/A (initial creation) → 1.0.0
List of modified principles: N/A (initial creation)
Added sections: All principles and sections as specified in requirements
Removed sections: N/A (initial creation)
Templates requiring updates: N/A / ✅ No updates needed - existing templates are generic enough to work with new principles
Follow-up TODOs: None
-->

# Todo Console Application Constitution

## Core Principles

### Agentic Development First
All development must follow agentic workflow: write spec → generate plan → break into tasks → implement with Qwen; No manual coding by the human developer is allowed; All code and plans must be produced by Qwen

### Spec-Driven Development
Development must be spec-driven using Spec-Kit Plus; All features must have specifications before implementation

### Test-First (NON-NEGOTIABLE)
TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced

### Python 3.13+ Standard
Python 3.13+ must be used for all development; All code must be compatible with this version

### In-Memory Architecture
Data must be stored in memory only (no database, no files, no persistence); Application must maintain state only during runtime

### Console-First Interface
Application must be a console/terminal app only (no GUI, no web); All interactions through command-line interface

## Technology Stack and Repository Requirements

UV must be used as package manager; Repository must include constitution file, specs_history folder, src folder, and README with setup instructions

## Quality Standards

All code must follow clean code principles, have modular structure, include error handling, and provide clear user prompts

## Governance

All PRs/reviews must verify compliance with agentic workflow; All code changes must be spec-driven; All development must use Qwen as the primary implementation agent

**Version**: 1.0.0 | **Ratified**: 2026-01-06 | **Last Amended**: 2026-01-06