# mneme-claude-ship-lab (synthetic)

Disposable lab repository for the CS1 Claude Ship coexistence experiment.
Everything here is synthetic: no customer data, credentials or proprietary
fixtures.

- `src/`: a tiny application (`app`, `web`, `payments`).
- `adr/`: two synthetic decisions with literal-tier typed rules (ADR-902,
  ADR-903).
- `.mneme/project_memory.json`: decision memory generated from `adr/` with the
  pinned `mneme-hq` CLI. Never hand-edited.
- `.github/workflows/mneme-trusted-gate.yml`: Mneme Core's trusted gate
  workflow, copied byte for byte.

Pull requests into `main` are evaluated by the required `mneme trusted gate`
check. Changes to `.mneme/` or `.github/` are always refused by the gate.
