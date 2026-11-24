---
id: ADR-903
title: The web layer must not import payments internals
status: accepted
priority: normal
date: 2026-11-24
scope: boundaries
supersedes: []
---

## Context

Synthetic decision for the CS1 coexistence lab. It is not a Mneme product
decision and exists only in this lab repository.

## Decision

Modules under `src/web/` reach payments only through `src.payments.api`. The
payments package itself may use its internals.

## Constraints

- FORBID_LITERAL:
    value: from src.payments.internal
    include_paths:
      - src/web/**
