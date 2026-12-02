# Advanced transfer: Test memory on a real open-source repository

Do this **after** the core workshop. This repo is intentionally not bundled into the ZIP.

```sh
mkdir -p external
cd external
git clone https://github.com/TheAlgorithms/Python.git
cd Python
git rev-parse HEAD  # save the SHA for repeatability
```

Proposed tasks: (1) map shortest-path implementations and their contracts; (2) create linked memory on algorithms, tests and design decisions; (3) new conversation, extend a helper while retrieving memory; (4) supersede a design decision and update tests. Keep notes in `../../memory/` so their ownership does not depend on the coding agent.

Harder alternative: `git clone https://github.com/ggml-org/llama.cpp.git`, but avoid required GPU/backend builds in a mixed-OS classroom.
