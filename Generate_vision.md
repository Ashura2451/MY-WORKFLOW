# Generate `.aios/vision.md`

> Compatibility entrypoint. The canonical vision is `.aios/vision.md`; this prompt is not a second truth source.

You are working inside a repository with workspace access.

Task: generate or refresh `.aios/vision.md` using the MY-WORKFLOW v2 vision model.

`.aios/vision.md` is canonical business truth. It must describe why the project exists, who benefits, what success means, and which principles are non-negotiable.

Do not invent business goals. Infer only from repository evidence. When evidence is insufficient, write `Business Owner Review Required`.

Return:

1. completed `.aios/vision.md`
2. assumptions requiring Business Owner review
3. confidence level
