# Architecture

This document outlines the structure, module boundaries, and design invariants of the CSV Validator CLI (`csv-validator`).

## Bird's-Eye Overview

The CSV Validator is a command-line tool that checks CSV files for missing required values and exact duplicate rows.

**Core Data Flow:**
1. **CLI & Input Validation (`validator.py`):** Parses command-line flags (`path` and `--required`), verifies the file exists, and confirms all required columns exist in the CSV header.
2. **CSV Parsing (`validator.py`):** Reads rows into memory as a list of dictionaries (`list[dict[str, str]]`) using `csv.DictReader` with `utf-8-sig` encoding.
3. **Rule Execution (`rules.py`):** Passes the parsed rows and header through an ordered list of `Rule` objects (`RequiredColumnsRule`, `DuplicateRowsRule`).
4. **Reporting & Exit (`validator.py`):** Prints human-readable problem strings to `stdout` and exits with a deterministic status code.

## Codemap

```text
.
├── .github/              # CI workflows (e.g., automated pytest checks)
├── validator.py          # CLI entry point, argument parsing, file I/O, rule orchestration, exit codes
├── rules.py              # Pure validation rule classes (`Rule`, `RequiredColumnsRule`, `DuplicateRowsRule`)
├── test_validator.py     # End-to-end CLI subprocess tests verifying stdout, stderr, and exit codes
├── test_rules.py         # Fast, isolated unit tests for individual rule classes
├── sample.csv            # Sample input dataset for manual testing and examples
├── README.md             # User-facing installation and CLI usage instructions
└── ARCHITECTURE.md       # System design, module boundaries, and invariants
