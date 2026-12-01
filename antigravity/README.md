# Antigravity

The Antigravity vault: `python3 install.py antigravity` from the [repository root](../README.md). Start `agy` in the subject folder and run `/teach`.

`vault/` here lands at the vault root:

```text
.agents/
└── skills/teach/      # This SKILL.md, plus the shared teach/ formats
```

Antigravity reads `AGENTS.md` and the workspace skills under `.agents/skills/`. Pi's graded Quiz has no Antigravity counterpart, so the skill asks multiple-choice questions with `ask_question` and grades the choice in its reply; open responses are plain chat questions.

No settings file is generated: Antigravity enables plugins in the global `~/.gemini/config/config.json`, so globally enabled plugins and their skills stay available in the vault.
