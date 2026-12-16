# Contract Migration Plan

- [x] Inventory all 17 source schemas and their actual consumers.
- [x] Separate permissive cross-repository wire models from office-local compiler validation.
- [x] Verify source byte identity through a committed manifest and migration test.
- [x] Generate Pydantic v2 and TypeScript declarations deterministically.
- [x] Package Python and npm artifacts with no additional runtime dependencies.
- [ ] Publish versioned artifacts and connect five consumers.
- [ ] Validate automated generation, publishing, and Dependabot configuration.

Harness must keep its documented stdlib-only core. Contract consumption belongs in an optional, explicitly namespaced integration surface, not its mandatory runtime.
