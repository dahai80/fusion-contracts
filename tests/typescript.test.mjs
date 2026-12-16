import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { test } from "node:test";
import ts from "typescript";

const packageJson = JSON.parse(await readFile(new URL("../package.json", import.meta.url), "utf8"));

test("npm package contains declarations only and no runtime dependencies", () => {
    assert.deepEqual(packageJson.dependencies, {});
    assert.equal(packageJson.types, "typescript/index.d.ts");
    assert.equal(packageJson.exports["."].types, "typescript/index.d.ts");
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
