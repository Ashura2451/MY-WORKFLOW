# AIOS — my-workflow

Initialize a consumer repository for the MY-WORKFLOW control plane:

Run:

```
python3 -m aios_control init
```

This creates a minimal `.aios/` governance structure containing:

- `.aios/vision.md`
- `.aios/architecture.md`
- `.aios/repo_truth.md`
- `.aios/decisions/` (directory)
- `.aios/evidence/` (directory)

Run the command from your repository root. The command is idempotent and will preserve existing files under `.aios/`.
