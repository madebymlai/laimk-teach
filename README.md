# laimk-teach

Single-subject Obsidian study vaults taught by an agent: one installer, one directory per agent.

- [`pi/`](pi/README.md): Pi, with the graded Quiz extension.
- [`claude/`](claude/README.md): Claude Code.
- [`antigravity/`](antigravity/README.md): Antigravity.

The three carry the same `teach` skill, each adapted to its agent's tools. A change to one agent's `SKILL.md` usually belongs in all three.

## Install a subject

Requires Python 3. Clone the repository once, then run the installer from the directory that should contain the new subject folder, naming the agent that will teach:

```sh
git clone https://github.com/madebymlai/laimk-teach ~/git/laimk-teach
python3 ~/git/laimk-teach/install.py pi   # or: claude, antigravity
```

The installer asks for a subject name. Entering `Linear Algebra` creates `./Linear Algebra/` with:

```text
Linear Algebra/
├── COURSE.md
├── SOURCES.md
├── Roadmap.md
├── AGENTS.md               # Points the agent at its teach skill
├── Sources/
├── topics/
├── lessons/
│   └── lessons.md          # Index grouped by linked topic headings
├── assets/
├── learning-records/
├── .obsidian/
│   ├── app.json
│   ├── community-plugins.json
│   └── plugins/
│       ├── style-html-viewer/
│       └── folder-notes/
└── the agent's project directory, with skills/teach/: see the agent's README
```

Open the subject folder using Obsidian's **Open folder as vault** and enable its bundled plugins when prompted. Start the agent from that same folder, trust the project when prompted, and invoke `teach` for onboarding (the command the installer prints). Open generated `.html` lessons directly in Obsidian; no local server is needed.

Preview without creating anything:

```sh
python3 ~/git/laimk-teach/install.py pi --dry-run
```

Reruns create missing files and preserve every existing file, including edited skills, extensions, plugins, notes, and settings. Existing files are reported as kept; this is not an updater. Destination symlinks and file/directory conflicts are rejected before writes. Run one installer at a time against a vault.

The installer works offline, copies local resources including Style HTML Viewer 1.0.5 and Folder Notes 1.8.26, and leaves global agent and Obsidian configuration alone. It does not install an agent or Obsidian, download resources, copy external courses, or launch a server. Unknown course facts remain marked unconfirmed until onboarding.

If `.obsidian/community-plugins.json` already exists, its plugin selection is preserved. Enable **Style HTML Viewer** and **Folder Notes** manually under Community plugins if needed, with other HTML viewers disabled. Existing Folder Notes settings are also preserved: the index uses the `{{folder_name}}` name template and `insideFolder` storage. Review those settings before changing them in an established vault.

## Layout

A vault is built from three trees, so each file has one home:

- [`vault/`](vault/): what every vault gets, including the Obsidian plugins. `{{subject}}` and `{{skill_dir}}` in its Markdown are filled in.
- [`teach/`](teach/): the skill's format references, shared by every agent and copied beside its `SKILL.md`.
- `<agent>/vault/`: copied over the vault root, holding what differs per agent: its `AGENTS.md`, its `SKILL.md` and any agent-only files.

[`install.py`](install.py) names each agent's skill directory and the settings it generates. Design: [docs/DESIGN.md](docs/DESIGN.md); memory contract: [docs/MEMORY.md](docs/MEMORY.md); provenance: [docs/SOURCES.md](docs/SOURCES.md).

## Lesson navigation

Click the **lessons folder name** to open `lessons/lessons.md`; its disclosure arrow still expands/collapses the folder. Without Folder Notes, open the Markdown file directly. Teach maintains this plain index; no dynamic overview or Dataview is required.

The index groups existing lessons under headings linking to their topic learning-outcome sheet:

```md
## [[topics/induction|Induction]]
- [[lessons/0001-first-induction-proof.html|0001 — First induction proof]]
```

Topic pages specify scope, entry prerequisites, required knowledge, observable skills, and concrete verification criteria with exact sources. They are requirements sheets, not theoretical summaries: explanations, worked examples, and proofs belong in lessons. Use [the topic format](teach/TOPIC-FORMAT.md). Topic pages do not list lessons or track progress. The index points to topics, not the reverse. Lesson pages link back to the index and their topic sheet. New vaults start with an empty index; lesson availability never implies completion.

Folder Notes is configured for navigation without automatic note creation, rename/move/delete synchronization, or generated overviews. Its AGPL license and corresponding-source directions are shipped with the unmodified plugin; see [provenance](docs/SOURCES.md). Folder-click behavior still needs a live Obsidian smoke test.

## Study routine

Onboarding builds and agrees `Roadmap.md` as the dated timeline through exam day. It changes only through explicit replanning when delays, substantial learning gaps, or changed constraints require it.

Each `teach` session reads that timeline and the learning records, then gives a timed recall → lesson → practice-and-feedback briefing. Recall targets the previous lesson actually studied and persistent difficulties. The briefing names the next lesson objective, sources, practice, and a budget that includes breaks and closing. Practice can use supplied exercises, generated questions, multiple-choice questions, or full written explanations; exercise sheets are optional.

`learning-records/` preserves what actually happened, how the student worked, assistance, results, and where to resume. Ordinary sessions leave the roadmap unchanged. These are skill instructions; live behavioral validation is still pending.

## Verify

```sh
python3 -B -m unittest discover -s tests -v
```

The tests run the installer for each agent against temporary directories and a temporary `HOME`; they do not touch your agent configuration. Pi also has a resource-loading smoke test: see [pi/README.md](pi/README.md).
