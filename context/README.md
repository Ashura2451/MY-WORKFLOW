# Project ORCHESTRA Context

This directory is the canonical source material for the generated `.orchestra/`
working context. It is not the ORCHESTRA runtime and is not project truth.

The installed CLI materializes this source together with the canonical skill,
contract, and protocol resources. Truth templates are used only to initialize
the consumer project's `.aios/`; they are not copied into `.orchestra/`. The
generated manifest identifies the
ORCHESTRA version, context schema, source content digest, and hashes of generated
files. Edit reusable context here in the ORCHESTRA source repository, then
release a new wheel and run `orchestra sync` in consumer projects.

## Executor Loading

The project-root `AGENTS.md` entrypoint directs repository-capable agents here.
Read the Execution Packet first, then load only the full skill files and support
material named for its required capabilities under `skills/`. For example, a
packet requiring `design` points to `skills/design/SKILL.md` and its relevant
guides. Do not load every skill for every task, and do not rely on global or
provider-native skill discovery. This generated context is a snapshot of the
central ORCHESTRA source; it is not a second authority or project truth.
