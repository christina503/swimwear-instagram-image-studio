# ChatGPT Website: First Login And Session Reuse

This is the user's chosen generation surface. Use normal visible ChatGPT UI through an available supported browser/computer-use tool. This reference is workflow guidance, not an OAuth integration, a password vault, or a guarantee of persistent authentication. Never create an API client out of a web login.

## Browser Choice

1. Read the browser tool's runtime documentation; for Windows native UI use the installed computer-use skill and its required guidance/confirmation references. Follow actual tool APIs, not guessed methods or selectors. Discover enabled browsers/tabs from the supported inventory. Prefer the user's specified browser, otherwise an existing ordinary persistent Chrome/Edge session where available; do not use incognito or create a temporary profile.
2. Only interact with the selected ChatGPT tab and relevant download/upload UI. Do not inspect unrelated chats or account history. Reuse a known ChatGPT tab if it is appropriate; otherwise open the official `https://chatgpt.com/` through the supported browser tool. Avoid sponsored/search-result login pages. Sign-in provider redirects must be part of the normal official login initiated by the user.
3. Reuse of the same browser profile is the persistence mechanism. Tool availability does not prove that its browser retains sessions across restarts. If the tool only offers ephemeral browsing, explain that limitation and offer a supported persistent user browser rather than promising future login reuse. Do not launch remote-debugging workarounds or copy profiles/cookies.

## First Use

An installation or skill upgrade does not require opening or signing in to ChatGPT. Start the login workflow when the user requests an actual image, or explicitly asks to set up login now.

- Inspect current UI. A signed-in composer/account UI with no blocking login gate is evidence of an active session; the URL alone is not. If a session already works, reuse it without making the user log in again.
- If signed out, tell the user: `首次使用需要你在 ChatGPT 页面手动登录。我不会读取或保存密码、验证码；登录完成后请把控制权交回。以后会优先复用这个浏览器的有效登录状态。`
- When the browser tool has a manual-takeover API, invoke it before asking the user to act. Do not guess its method name; read returned docs. While takeover is pending, make no browser calls and do not emit completion. Resume only when the user returns/unblocks control. For a native UI tool without takeover, stop input and ask the user to sign in manually; wait for their confirmation before inspecting again.
- User enters passwords, passkeys, social sign-in, recovery steps, MFA and CAPTCHAs themselves. Never request them in chat, read password stores, capture auth cookies/local storage, or attempt challenge bypass. Do not change security, subscription, privacy or account settings.
- After control returns, inspect the actual UI again. If the wrong account is apparent or multiple choices are ambiguous, ask which account to use; do not switch or log out silently. Verify image generation is available in this session. Do not purchase a plan or infer capability from a profile avatar alone.
- Only after verification, record the non-secret session locator described below. Do not claim login completion based solely on the user's message or on saved metadata.

## Later Uses

Read the saved browser locator as a hint, rediscover current browser/tabs, and inspect the selected ChatGPT UI. Browser/tab IDs can be stale. If the session is active, proceed without a new login request. If metadata is missing but the existing session is active, use it and record the locator; do not force reauthorization merely because a file is missing.

If a login gate, expiry or security challenge appears, mark the last session check as `reauth_required` and use the same manual takeover flow. Distinguish sign-in issues from generation quotas, unavailable features, network errors and moderation failures. Quota exhaustion is not solved by logging in again; stop and report the shown limit, do not rotate accounts or silently move to paid API.

Leave the profile and session intact after completion: no logout, clear-cookies action, profile deletion, or automatic account switch. Do not promise access survives expiry, browser-data clearing, logout, profile/device changes or provider security checks.

## Non-Secret Session Locator

At first verified use, store `<CODEX_HOME>/skill-state/swimwear-instagram-image-studio/browser-session.json` (fallback `~/.codex/skill-state/...`). Do not store it in distributable skill assets or the project repository. Create/update it only from observed runtime evidence. Example schema, not a preauthorized session:

```json
{
  "schema_version": 1,
  "route": "chatgpt_website",
  "origin": "https://chatgpt.com",
  "browser_provider": "<observed provider>",
  "tab_id_hint": "<observed id, optional>",
  "verified_at": "<ISO timestamp with timezone>",
  "status": "verified"
}
```

Allow only the keys above. Do not store passwords, email addresses, tokens, cookies, local-storage dumps, screenshots of sign-in, or claims such as `permanent_login: true`. A `verified` record means verified at that timestamp, not guaranteed authenticated now. The browser, not this JSON, stores the session. Do not create a fake success record during installation.

## Generate And Retrieve

1. Start a fresh ChatGPT conversation for a new job unless the user names an existing one or is revising the current image. This avoids mixing products across unrelated conversations. This is a website conversation, not a new Codex chat.
2. For model/creative modes attach the actual local swimsuit and relevant authorized style reference using documented upload UI. Verify attachment thumbnails/readiness before submitting. Uploading these job inputs is part of the user's image request, not permission to upload unrelated files. Keep exact product invariants and role mapping in the prompt.
3. Use the visible Create image/image-generation control if present, or an explicit image-creation prompt if supported by the current UI. Do not rely on fixed menu labels/models or entitlement assumptions. Submit one job per selected mode and verify submission before another click; avoid duplicate generations after timeouts. If submission state is ambiguous, inspect the existing conversation before retrying.
4. Wait for visible completion with bounded checks (normally up to 10 minutes per generation). Stop for meaningful errors, quota limits or user action. If timed out, report the pending job and preserve its conversation instead of starting duplicates. Request at most two corrections for failed visual checks.
5. Use ChatGPT's visible image download control or another tool-documented asset-download facility. Save the actual original file and verify it opens, its pixel dimensions, and correspondence to this job. Preserve this downloaded file byte-for-byte; it may contain C2PA or other source credentials. Never use a screenshot/thumbnail as a full-resolution master; do not scrape hidden image URLs or authenticated backend endpoints. If original download is unavailable, report the blocker or ask the user to download it manually through takeover.
6. Run the existing export/QA workflow from a copy or read-only source. Record `generation_route: chatgpt_website`, actual source dimensions, original SHA-256 and source conversation locator in the run brief, without unrelated history or credentials. Record every crop, resize, overlay or transcode as a derivative operation. Do not remove or conceal C2PA/Content Credentials. Local resizing cannot prove native 4K quality, and it may prevent embedded credentials from remaining verifiable; disclose that status rather than claiming they were preserved.
7. Follow browser-tool tab marking and completion requirements at every boundary, including before other tools or final replies. Never emit browser completion during pending manual takeover. Preserve the authenticated profile and user tabs.

## Recovery Examples

- First run, already signed in: verify and generate; do not ask for a redundant login.
- New run, saved tab ID missing: rediscover the same browser's current ChatGPT session; do not assume logout.
- Composer visible, generation quota reached: report quota; no login loop or API switch.
- Browser is ephemeral or inaccessible: disclose that session reuse cannot be guaranteed in that surface; request a supported persistent browser only as needed.
- User asks only to upgrade the skill: edit and validate files; do not claim that browser login or image generation was tested.
