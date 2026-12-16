# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Purpose

Canonical versioned JSON Schema contracts for Fusion Office, with generated Python Pydantic models and TypeScript declarations. This package does not depend on `fusion-harness` or any business repository.

## Commands

Use the shared workspace Python environment:

```bash
source ../.venv/bin/activate
python -m pip install -e ".[test]"
python -m pytest tests/ -q
python -m pytest tests/test_contracts.py::test_schema_manifest -v
ruff check src scripts tests
```

Generate Python and TypeScript artifacts:

```bash
python scripts/generate.py
node --test tests/typescript.test.mjs
```

Package publication is tag-driven. Keep `pyproject.toml`, `package.json`, and `src/fusion_contracts/__init__.py` on the same version.

## Architecture

`contracts/*.schema.json` are the authoritative cross-repository wire contracts. `contracts/manifest.json` pins their SHA-256 digests. `src/fusion_contracts/generated/` contains generated Pydantic models; `typescript/index.d.ts` contains generated TypeScript types. Consumers import generated models or schemas directly, never through `fusion-harness`.

Runtime Python dependencies are limited to Pydantic. TypeScript emits declarations only, with no runtime code or dependencies. Generation and test tools are development-only dependencies.

Code comments and logs are English-only. Use four-space indentation and no docstrings.
