import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { test } from "node:test";
import ts from "typescript";

const packageJson = JSON.parse(await readFile(new URL("../package.json", import.meta.url), "utf8"));

test("npm package contains declarations only and no runtime dependencies", () => {
    assert.deepEqual(packageJson.dependencies, {});
    assert.equal(packageJson.types, "typescript/index.d.ts");
    assert.equal(packageJson.exports["."].types, "./typescript/index.d.ts");
});

test("all 17 contracts have generated TypeScript declarations", async () => {
    const manifest = JSON.parse(await readFile(new URL("../contracts/manifest.json", import.meta.url), "utf8"));
    const declarations = await readFile(new URL("../typescript/index.d.ts", import.meta.url), "utf8");
    assert.equal(Object.keys(manifest).length, 17);
    for (const name of Object.keys(manifest)) {
        const schema = JSON.parse(await readFile(new URL(`../contracts/${name}.json`, import.meta.url), "utf8"));
        const namespace = name.split("_").map((part) => part.charAt(0).toUpperCase() + part.slice(1)).join("");
        assert.match(declarations, new RegExp(`export namespace ${namespace} \\{`), name);
        assert.match(declarations, new RegExp(`export (?:type|interface) ${schema.title ?? "Model"}(?: | =|<)`), name);
    }
    const sourceFile = ts.createSourceFile("index.d.ts", declarations, ts.ScriptTarget.Latest, true, ts.ScriptKind.TS);
    assert.equal(sourceFile.parseDiagnostics.length, 0);
});

test("shared definitions resolve to one canonical declaration", async () => {
    const declarations = await readFile(new URL("../typescript/index.d.ts", import.meta.url), "utf8");
    assert.equal(declarations.match(/export interface SlideNode \{/g)?.length, 1);
    assert.equal(declarations.match(/export interface BestRevision \{/g)?.length, 1);
    assert.equal(declarations.match(/export interface BudgetConfig \{/g)?.length, 1);
    assert.equal(declarations.match(/export interface RetryCounters \{/g)?.length, 1);
    assert.equal(declarations.match(/export interface SlidePatchHistory1 \{/g), null);
    assert.match(declarations, /export namespace SlideNode \{[\s\S]*?export interface Body \{[\s\S]*?\n\}/);
    assert.match(declarations, /export type SlideNode = import\("\.\/index\.js"\)\.SlideNode\.SlideNode;/);
    assert.match(declarations, /export type Model = PatchOperation\.Model\[\];/);
    const source = `
        import type { DeckAst, DeckJobState, DeliveryResult, JobStateEnum, PatchOperation, PatchOperationList, SlideNode } from "./typescript/index.js";
        type Equal<A, B> = (<T>() => T extends A ? 1 : 2) extends (<T>() => T extends B ? 1 : 2) ? true : false;
        type Expect<T extends true> = T;
        type SlideIdentity = Expect<Equal<DeckAst.SlideNode, SlideNode.SlideNode>>;
        type NestedSlideIdentity = Expect<Equal<PatchOperation.ReplaceSlideOp["slide"], SlideNode.SlideNode>>;
        type ListIdentity = Expect<Equal<PatchOperationList.Model, PatchOperation.Model[]>>;
        type BestRevisionIdentity = Expect<Equal<NonNullable<DeckJobState.DeckJobState["best_revision"]>, import("./typescript/index.js").BestRevision.BestRevision>>;
        type BudgetIdentity = Expect<Equal<NonNullable<DeckJobState.DeckJobState["budget"]>, import("./typescript/index.js").BudgetConfig.BudgetConfig>>;
        type RetryIdentity = Expect<Equal<NonNullable<DeckJobState.DeckJobState["retries"]>, import("./typescript/index.js").RetryCounters.RetryCounters>>;
        type HistoryIdentity = Expect<Equal<NonNullable<DeckJobState.DeckJobState["slide_patch_history"]>[string], import("./typescript/index.js").SlidePatchHistory.SlidePatchHistory>>;
        type JobStateIdentity = Expect<Equal<NonNullable<DeckJobState.DeckJobState["state"]>, JobStateEnum.JobState>>;
        type DeliveryStateIdentity = Expect<Equal<DeliveryResult.DeliveryResult["status"], JobStateEnum.JobState>>;
        const operation: PatchOperation.Model = { op: "delete_slide", slide_id: "slide-01" };
        const operations: PatchOperationList.Model = [operation];
        void operations;
    `;
    const fileName = "contract-identity.ts";
    const options = {
        noEmit: true,
        strict: true,
        skipLibCheck: false,
        target: ts.ScriptTarget.ES2020,
        module: ts.ModuleKind.ESNext,
        moduleResolution: ts.ModuleResolutionKind.Bundler,
    };
    const host = ts.createCompilerHost(options);
    const sourceFile = ts.createSourceFile(fileName, source, options.target, true);
    const originalGetSourceFile = host.getSourceFile.bind(host);
    host.getSourceFile = (requestedFile, languageVersion, onError, shouldCreateNewSourceFile) => (
        requestedFile === fileName ? sourceFile : originalGetSourceFile(requestedFile, languageVersion, onError, shouldCreateNewSourceFile)
    );
    const program = ts.createProgram([fileName], options, host);
    const diagnostics = ts.getPreEmitDiagnostics(program).map((diagnostic) => ts.flattenDiagnosticMessageText(diagnostic.messageText, "\n"));
    assert.deepEqual(diagnostics, []);
});
