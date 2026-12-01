# Claude Code

The Claude Code vault: `python3 install.py claude` from the [repository root](../README.md). Start `claude` in the subject folder, trust it when prompted, and run `/teach`.

`vault/` here lands at the vault root:

```text
CLAUDE.md              # Imports AGENTS.md
.claude/
├── settings.json      # Generated: the user's plugins and personal skills turned off
└── skills/teach/      # This SKILL.md, plus the shared teach/ formats
```

Pi's graded Quiz has no Claude Code counterpart, so the skill asks multiple-choice questions with `AskUserQuestion` and grades the choice in its reply. Open responses are plain chat questions, since `AskUserQuestion` needs options. The terminal does not typeset LaTeX, so the skill writes math in chat with Unicode.

## Settings

Claude Code has no pattern filter like Pi's, so the installer lists what to turn off when it runs: every plugin enabled in `${CLAUDE_CONFIG_DIR:-~/.claude}/settings.json` goes into `enabledPlugins` as `false`, and every skill under `~/.claude/skills/` into `skillOverrides` as `"off"`. Project settings take precedence over user settings, so these stay off in the vault and on everywhere else. Plugins or skills added after installation stay on in the vault until you add them to `.claude/settings.json`. Built-in tools, including web search and fetch, stay available.

Existing `.claude/settings.json` files are preserved on reruns.
