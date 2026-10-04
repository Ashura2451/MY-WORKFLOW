# ORCHESTRA Executor Entry Point

This is a provider-neutral, generated entry point for repository-capable agents.
Before implementation, read:

- `.orchestra/roles/EXECUTOR.md`
- `.orchestra/README.md`
- the protocol and contract references named by the Execution Packet
- each selected capability under `.orchestra/skills/`
- the consumer project's `.aios/vision.md`, `.aios/architecture.md`, and
  `.aios/repo_truth.md`
- the project-root `DESIGN.md` for material UI work, when present

`.aios/` is project truth. `.orchestra/` is generated reusable operating
context. Application files are product implementation. `DESIGN.md` is the
consumer product's own design direction. Do not treat `.orchestra/` as business
or architecture truth, and do not rely on global skill discovery for required
capabilities.
