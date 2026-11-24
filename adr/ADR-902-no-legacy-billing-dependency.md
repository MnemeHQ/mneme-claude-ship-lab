---
id: ADR-902
title: Application code must not depend on the retired billing module
status: accepted
priority: normal
date: 2026-11-24
scope: dependencies
supersedes: []
---

## Context

Synthetic decision for the CS1 coexistence lab. It is not a Mneme product
decision and exists only in this lab repository.

## Decision

Code under `src/` must not import the retired billing module. Billing goes
through the payments package's public API.

## Constraints

- FORBID_LITERAL:
    value: import legacy_billing
    include_paths:
      - src/**
