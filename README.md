# Swimwear Instagram Image Studio

A Codex skill for generating BERLOOK-oriented swimwear Instagram artwork through a user-authorized ChatGPT browser session.

It supports:

- ocean quote posts;
- seven one-image creative templates;
- product development boards and template-locked transformations;
- realistic adult coastal model try-ons;
- 4:5 Instagram exports and auditable export manifests;
- first-use manual ChatGPT login with later browser-session reuse.

## Install

Clone the repository into your Codex skills directory:

```powershell
git clone https://github.com/christina503/swimwear-instagram-image-studio.git "$HOME/.codex/skills/swimwear-instagram-image-studio"
```

Restart or reload Codex so it can discover the skill.

## Requirements

- A supported user-controlled browser session for the default ChatGPT website workflow.
- Python 3 with Pillow for `scripts/export_post.py`.
- A clear product image for creative posts and model try-ons.

No API key is required for the default browser workflow. The optional API route requires separate explicit authorization and a locally configured `OPENAI_API_KEY`.

## Provenance

The workflow preserves downloaded originals and does not remove or conceal C2PA/Content Credentials. Export manifests record the original SHA-256 and identify resized or transcoded files as derivatives. AI-generated disclosure remains required where applicable.

## Public Asset Policy

This public repository intentionally excludes user-supplied and third-party visual reference files. The skill uses detailed textual layout specifications and can inspect references supplied by the user at runtime.

## Tests

```powershell
python -m unittest scripts/test_export_post.py -v
```

## License

MIT. This project is an independent community skill and is not an official OpenAI product.
