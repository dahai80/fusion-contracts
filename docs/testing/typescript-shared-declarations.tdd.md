# TypeScript shared declaration TDD evidence

## Scope

Journeys were derived from the canonical contract migration requirements: consumers must resolve one shared declaration for a shared schema model, and installed packages must resolve through Node package exports.

## RED evidence

The declaration-count test was run against the duplicated generated declarations:

```text
npm test
AssertionError [ERR_ASSERTION]: 4 !== 1
```

Four `SlideNode` interfaces existed instead of one. The package export regression was reproduced independently:

```text
node --test --test-name-pattern 'npm package' tests/typescript.test.mjs
AssertionError [ERR_ASSERTION]:
+ 'typescript/index.d.ts'
- './typescript/index.d.ts'
```

## Implementation

`json-schema-to-typescript` output is wrapped in contract namespaces. The generator then uses the TypeScript AST to replace duplicated shared declarations with aliases to their canonical namespaces. Same-name namespace collisions use an explicit type-only import. The package root export now uses the Node-required relative path.

## GREEN evidence

```text
npm test
tests 3, pass 3, fail 0
npm run typecheck
exit 0
python -m pytest tests/ -q
11 passed
ruff check src scripts tests build_backend.py
No issues found
python -m build && python -m twine check dist/*
both distributions PASSED
```

The generated npm tarball was installed into the isolated Site worktree. Its package-resolution, schema-digest, type-identity, and runtime type-only checks passed; the full Site test run reported 235 passed and 0 failed.

## Guarantees

| Guarantee | Test | Result |
|---|---|---|
| Package root declarations resolve through Node exports | `tests/typescript.test.mjs:npm package contains declarations only and no runtime dependencies` | PASS |
| All 17 schemas have syntactically valid declarations | `tests/typescript.test.mjs:all 17 contracts have generated TypeScript declarations` | PASS |
| Shared types have one canonical interface and compatible aliases | `tests/typescript.test.mjs:shared definitions resolve to one canonical declaration` | PASS |
| Generated declarations pass strict TypeScript checking | `npm run typecheck` | PASS |
| Python models and schema integrity remain intact | `python -m pytest tests/ -q` | PASS |

## Coverage and gaps

Python coverage was previously measured at 96.77%. The generator has no configured JavaScript line-coverage runner. No production deployment is claimed by this report.
