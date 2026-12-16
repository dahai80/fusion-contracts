import { mkdir, readFile, writeFile } from "node:fs/promises";
import { compile } from "json-schema-to-typescript";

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
await mkdir(new URL("typescript/", root), { recursive: true });
await writeFile(new URL("typescript/index.d.ts", root), `${declarations.join("\n")}\n`);
console.log(`Generated TypeScript declarations for ${Object.keys(manifest).length} contracts`);
