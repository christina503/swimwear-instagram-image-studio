# Explicit API Opt-In Only

This is an optional alternative to the default ChatGPT website workflow, not its authentication mechanism. Read installed `imagegen`, `references/cli.md` and `references/image-api.md` at execution. Use its bundled `scripts/image_gen.py` unchanged. Browser login never supplies API authentication; do not extract browser cookies or session tokens for this route.

Set `OPENAI_API_KEY` locally; never paste/log it or store it in the skill. Check availability as a boolean only; stop before live calls if absent. ChatGPT subscriptions and API credentials are not interchangeable.

Under the bundled imagegen skill's documented GPT Image 2 constraints at authoring time, `2560x3200` is a valid 4:5 candidate (8,192,000 pixels, edges divisible by 16); `3072x3840` exceeds that native pixel budget. Verify current limits when executing. Do not blindly send export dimensions as native size. Report original dimensions and upscaling honestly. Never silently downgrade the model. Agree quantity before paid runs. Default one generation per selected mode and at most two correction attempts, sequentially. Stop for auth, billing, moderation or persistent service failure rather than replaying batches.

Replace placeholders with actual paths and an available Python runtime:

```powershell
python '<imagegen-script>' generate --prompt-file '<prompt.txt>' --size 2560x3200 --quality high --out '<run>/quote-source.png' --dry-run
python '<imagegen-script>' edit --image '<swimsuit.png>' --prompt-file '<prompt.txt>' --size 2560x3200 --quality high --out '<run>/model-source.png' --dry-run
```

Remove `--dry-run` only for explicitly authorized live API execution after payload validation. Repeated `--image` flags supply multiple actual references in role order. A text-only `generate-batch` cannot replace reference-image edit jobs. Persist prompt, model, input roles, actual native dimensions and errors without credentials; export and visually inspect afterward.

Verification locations: OpenAI image generation guide and Images API reference on developers.openai.com / platform.openai.com; Instagram Help Center photo resolution documentation on help.instagram.com. These are locations to check, not a claim that live pages were retrieved during installation.
