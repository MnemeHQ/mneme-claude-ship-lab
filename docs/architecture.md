# Architecture (synthetic)

This lab application has three packages:

- `src/app`: entry point and settings.
- `src/web`: request routing.
- `src/payments`: a public API module and private internals.

Two recorded decisions govern it (see `adr/`):

- ADR-902: application code does not depend on the retired billing module.
- ADR-903: the web layer reaches payments only through the public API module.

Both are enforced at the pull-request boundary by the `mneme trusted gate`
check, which reads the decision memory from the trusted base branch.
