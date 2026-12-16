import { mkdir, readFile, writeFile } from "node:fs/promises";
import { compile } from "json-schema-to-typescript";
import ts from "typescript";

const root = new URL("../", import.meta.url);
const manifest = JSON.parse(await readFile(new URL("contracts/manifest.json", root), "utf8"));
const declarations = ["/* Generated from canonical JSON Schema. Do not edit manually. */"];
for (const name of Object.keys(manifest).sort()) {
    const schema = JSON.parse(await readFile(new URL(`contracts/${name}.json`, root), "utf8"));
    const rootName = schema.title ?? "Model";
    const output = await compile(schema, rootName, {
        customName: (candidate, keyName) => candidate.$id && !keyName ? rootName : undefined,
        additionalProperties: true,
        bannerComment: "",
        declareExternallyReferenced: true,
        enableConstEnums: false,
        strictIndexSignatures: false,
        style: { semi: true, singleQuote: false, tabWidth: 4 },
        unreachableDefinitions: false,
    });
    const namespace = name.split("_").map((part) => part.charAt(0).toUpperCase() + part.slice(1)).join("");
    declarations.push(`export namespace ${namespace} {\n${output}\n}`);
}

const sharedAliases = {
    DeckAst: {
        SlideNode: "SlideNode.SlideNode",
        Body: "SlideNode.Body",
    },
    DeckJobState: {
        JobState: "JobStateEnum.JobState",
        BestRevision: "BestRevision.BestRevision",
        SlidePatchHistory1: "SlidePatchHistory.SlidePatchHistory",
        RetryCounters: "RetryCounters.RetryCounters",
        BudgetConfig: "BudgetConfig.BudgetConfig",
    },
    DeliveryResult: {
        JobState: "JobStateEnum.JobState",
    },
    PatchOperation: {
        SlideNode: "SlideNode.SlideNode",
        Body: "SlideNode.Body",
    },
    PatchOperationList: {
        SlideNode: "SlideNode.SlideNode",
        Body: "SlideNode.Body",
        ReplaceSlideOp: "PatchOperation.ReplaceSlideOp",
        InsertAfterOp: "PatchOperation.InsertAfterOp",
        DeleteSlideOp: "PatchOperation.DeleteSlideOp",
        ReorderSlidesOp: "PatchOperation.ReorderSlidesOp",
        Model: "PatchOperation.Model[]",
    },
};
const generated = `${declarations.join("\n")}\n`;
const sourceFile = ts.createSourceFile("index.d.ts", generated, ts.ScriptTarget.Latest, true, ts.ScriptKind.TS);
const replacements = [];
for (const statement of sourceFile.statements) {
    if (!ts.isModuleDeclaration(statement) || !ts.isIdentifier(statement.name) || !ts.isModuleBlock(statement.body)) {
        continue;
    }
    const aliases = sharedAliases[statement.name.text] ?? {};
    for (const member of statement.body.statements) {
        if (!(ts.isInterfaceDeclaration(member) || ts.isTypeAliasDeclaration(member)) || !(member.name.text in aliases)) {
            continue;
        }
        const target = aliases[member.name.text];
        const reference = target.startsWith(`${member.name.text}.`) ? `import("./index.js").${target}` : target;
        replacements.push({
            namespace: statement.name.text,
            name: member.name.text,
            start: member.getStart(sourceFile),
            end: member.end,
            alias: `export type ${member.name.text} = ${reference};`,
        });
    }
}
for (const [namespace, aliases] of Object.entries(sharedAliases)) {
    const expected = Object.keys(aliases).length;
    const actual = replacements.filter((replacement) => replacement.namespace === namespace).length;
    if (actual !== expected) {
        throw new Error(`TypeScript shared declaration link mismatch for ${namespace}: ${actual}/${expected}`);
    }
}
let linked = generated;
for (const replacement of replacements.sort((left, right) => right.start - left.start)) {
    linked = `${linked.slice(0, replacement.start)}${replacement.alias}${linked.slice(replacement.end)}`;
}
await mkdir(new URL("typescript/", root), { recursive: true });
await writeFile(new URL("typescript/index.d.ts", root), linked);
console.log(`Generated TypeScript declarations for ${Object.keys(manifest).length} contracts with ${replacements.length} canonical aliases`);
