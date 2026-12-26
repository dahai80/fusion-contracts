# Fusion Contracts

Canonical, versioned JSON Schemas for Fusion Office cross-repository integration. Python consumers receive generated Pydantic v2 models; TypeScript consumers receive declarations and the same JSON Schemas. `fusion-harness` is not a dependency.

## Install

```bash
python -m pip install fusion-contracts==0.1.0
npm install @fusion-contract/contracts@0.1.0
brew tap dahai80/tap
brew install fusion-contracts
```

The Homebrew and PyPI installations provide the same CLI:

```bash
fusion-contracts list
fusion-contracts verify
fusion-contracts path deck_ast
```

Python models are exported from the package root and their owning contract modules:

```python
from fusion_contracts import DeckAST, DeleteSlideOp
from fusion_contracts.generated.deck_ast import DeckAST as ModuleDeckAST

deck = DeckAST(meta={}, theme={}, slides=[])
operation = DeleteSlideOp(op="delete_slide", slide_id="slide-01")
assert DeckAST is ModuleDeckAST
```

Raw schemas are packaged with the Python distribution:

```python
import json
from fusion_contracts import CONTRACTS_DIR

schema = json.loads((CONTRACTS_DIR / "deck_ast.json").read_text())
```

TypeScript is types-only:

```typescript
import type { DeckAst, SlideNode, PatchOperation } from "@fusion-contract/contracts";

const deck: DeckAst.DeckAST = {
    meta: {},
    theme: {},
    slides: [] as SlideNode.SlideNode[],
};
const operation: PatchOperation.Model = { op: "delete_slide", slide_id: "slide-01" };

// Resolve JSON Schemas at runtime through require.resolve or import.meta.resolve:
// "@fusion-contract/contracts/contracts/deck_ast.json"
```

## Scope

The 17 schemas migrated from `fusion-site/contracts/` are the canonical cross-repository wire models. The richer office compiler AST remains an office-local implementation contract: replacing it with the permissive wire schema would remove compiler validation and is outside this migration.

## Development

```bash
python -m pip install -e ".[test,generate]"
npm install
python scripts/generate.py
python -m pytest tests/ -q
npm test
npm run typecheck
```

Generation writes deterministic artifacts. CI fails when committed outputs differ from generated output. `contracts/manifest.json` records the migrated SHA-256 digest of every schema. Original schema filenames, `$id` values, and bytes are unchanged.

## Release

`v*` tags publish matching versions to PyPI through GitHub OIDC trusted publishing and npm through the release environment's `NPM_TOKEN`, with npm provenance enabled. Version fields must match before tagging. Dependabot is configured in consumer repositories for Python and npm version updates. The Homebrew formula is versioned independently in `dahai80/homebrew-tap` and consumes the published PyPI sdist.

## License

Apache-2.0
