# Fusion Contracts

Fusion Office 跨仓 JSON Schema 单一来源，提供自动生成的 Pydantic v2 模型和 TypeScript 类型。独立发布，不依赖 fusion-harness。

## 安装

```bash
python -m pip install fusion-contracts==0.1.0
npm install @fusion-contract/contracts@0.1.0
brew tap dahai80/tap
brew install fusion-contracts
```

PyPI 和 Homebrew 安装均提供契约检查命令：

```bash
fusion-contracts list
fusion-contracts verify
fusion-contracts path deck_ast
```

Python 模型可从包根目录或对应契约模块导入：

```python
from fusion_contracts import DeckAST, DeleteSlideOp
from fusion_contracts.generated.deck_ast import DeckAST as ModuleDeckAST

assert DeckAST is ModuleDeckAST
```

```typescript
import type { DeckAst, SlideNode, PatchOperation } from "@fusion-contract/contracts";

const deck: DeckAst.DeckAST = {
    meta: {},
    theme: {},
    slides: [] as SlideNode.SlideNode[],
};
const operation: PatchOperation.Model = { op: "delete_slide", slide_id: "slide-01" };
```

## 范围

迁移 `fusion-site/contracts/` 中的 17 个跨仓 wire 契约。Office 编译器的严格 AST 模型包含额外语义校验，仍归 office 本地管理；不能用宽松 wire schema 替换，否则会丢失编译校验。

## 开发

```bash
python -m pip install -e ".[test,generate]"
npm install
python scripts/generate.py
python -m pytest tests/ -q
npm test
npm run typecheck
```

`contracts/manifest.json` 保存 17 个原始 schema 的 SHA-256。文件名、`$id` 与字节保持不变。生成工具只在开发环境使用，Python 运行时仅依赖 Pydantic，TypeScript 无运行时依赖。

## 发布

`v*` tag 通过 GitHub OIDC Trusted Publishing 发布 PyPI；npm 使用 release 环境中的 `NPM_TOKEN` 并启用 provenance。发 tag 前必须统一 Python 和 npm 版本。消费仓通过 Dependabot 接收版本升级 PR。Homebrew 公式在 `dahai80/homebrew-tap` 独立版本管理，安装源为已发布的 PyPI sdist。
