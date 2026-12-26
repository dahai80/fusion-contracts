# Contract Migration Plan

- [x] Inventory all 17 source schemas and their actual consumers.
- [x] Separate permissive cross-repository wire models from office-local compiler validation.
- [x] Verify source byte identity through a committed manifest and migration test.
- [x] Generate Pydantic v2 and TypeScript declarations deterministically.
- [x] Package Python and npm artifacts with no additional runtime dependencies.
- [x] Publish versioned artifacts and connect five consumers. PyPI `fusion-contracts` 0.1.0/0.1.1, npm `@fusion-contract/contracts@0.1.1` (npm org `fusion` is taken; scope moved to `fusion-contract`), Homebrew tap formula. Consumers: fusion-office (#147/#148, deployed), fusion-cowork (#836), fusion-agent-studio (#919), fusion-harness (#337), fusion-site (#274, deployed; in-tree `contracts/` deleted).
- [x] Validate automated generation, publishing, and Dependabot configuration. Tag-driven release workflow publishes PyPI + npm + GitHub Release in one run (v0.1.1 verified green); Dependabot bump PRs #2-#6/#11/#12 merged, typescript capped below 6 (7.x removes the legacy compiler API).

Harness must keep its documented stdlib-only core. Contract consumption belongs in an optional, explicitly namespaced integration surface, not its mandatory runtime.
