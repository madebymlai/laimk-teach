# Pi

The Pi vault: `python3 install.py pi` from the [repository root](../README.md). Start `pi` in the subject folder, trust the project when prompted, and run `/skill:teach`.

`vault/` here lands at the vault root:

```text
.pi/
├── settings.json      # Generated: subject-local global-extension and skill filters
├── skills/teach/      # This SKILL.md and agents/openai.yaml, plus the shared teach/ formats
└── extensions/quiz.ts
```

## Quiz

`quiz` is a graded sibling of `ask_user_question`: it poses an options-only question with a correct answer, grades the selection instantly, and shows the feedback to both student and agent. Open responses go through the global `ask_user_question` without options; no duplicate is installed. Provenance: [docs/SOURCES.md](../docs/SOURCES.md).

## Settings

The generated `.pi/settings.json` keeps global Ask User Question, Web Search, and Web Fetch, and excludes the other extensions auto-discovered under `~/.pi/agent/extensions/`, including CBMem. Local Quiz remains enabled. The paths use the installing user's home directory and the existing global entrypoints (`ask-user-question.ts`, `web-search/index.ts`, `web-fetch/index.ts`); missing global tools are not installed. Additional extensions later added under that global directory are also excluded in the subject. Global package-based extensions are outside this directory filter.

The settings also exclude skills under `~/.pi/agent/skills/`, including skills added there later, while keeping the bundled local `teach` skill enabled. Skills from packages or other directories are outside this filter. Global settings remain unchanged.

Existing `.pi/settings.json` files are preserved on reruns, so an existing vault's extension and skill selection is not automatically upgraded. Restart Pi from the subject folder after changing its settings.

## Verify

The smoke test installs a vault against a temporary `HOME` and loads its resources through the installed Pi, with no model requests:

```sh
node pi/tests/smoke-pi.mjs "$(npm root -g)/@earendil-works/pi-coding-agent/dist/index.js"
```
