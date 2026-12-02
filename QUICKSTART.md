# Workshop desk card for Build Stuff 26' participants

**01 · Set up**

```sh
# macOS: bash setup/setup-macos.sh
# Linux: bash setup/setup-linux.sh
# Windows PowerShell: .\setup\setup-windows.ps1
```

**02 · Run**

```sh
# macOS: bash setup/run-macos.sh
# Linux: bash setup/run-linux.sh
# Windows: .\setup\run-windows.ps1
```

Open http://127.0.0.1:8765. Click a few attractions. Open the **Memory graph** tab.

**03 · Connect one agent**

Use `integrations/README.md`. Test that the Basic Memory tool returns the decision in `memory/decisions/DEC-001-distance.md`. If an agent cannot connect, read the Markdown manually, then continue the code exercise.

**04 · Exercise path**

1. `exercises/01-create-memory.md`
2. `exercises/02-build-feature.md`
3. `exercises/03-fresh-session.md`
4. `exercises/04-correct-memory.md`
5. `exercises/05-portability.md`

**05 · Run tests**

```sh
python -m unittest discover -s tests -v
```

**One rule:** store the useful, durable decisions outside the agent; do not turn a whole chat transcript into permanent memory.
