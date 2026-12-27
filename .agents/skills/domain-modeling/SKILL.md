---
name: domain-modeling
description: Model domain concepts, vocabulary, ownership, relationships, lifecycle states and invariants to reduce semantic ambiguity and incorrect module boundaries.
license: MIT
metadata:
  version: "1.0.0"
  profile: specialist
  category: architecture
  risk: safe
---

# Domain Modeling

## When to Use
- Domain terms are overloaded or inconsistent.
- Related data/behavior has unclear ownership across modules.
- State transitions, lifecycle, permissions or calculations are non-trivial.

## When Not to Use
Small isolated change with a stable model.

## Procedure
1. Extract domain nouns, roles, events, decisions and business verbs.
2. Create glossary; record synonyms and ambiguity.
3. Identify entities, value objects, aggregates or equivalent boundaries without imposing jargon.
4. Define identity, ownership, lifecycle, relationships, cardinality and source of truth.
5. Model states/transitions, guards, side effects, terminal states and retries.
6. Express invariants independent of UI/infrastructure.
7. Identify bounded contexts/module seams and contracts.
8. Check duplicated ownership, cyclic dependencies, hidden shared state and inconsistent units/time semantics.
9. Validate with real scenarios and edge cases.

## Verification
Important concepts have one definition; transitions are guarded/testable; ownership is explicit; tests target public seams.

## Outputs
Glossary, entity/relationship map, state model, invariants, ownership and candidate interfaces.

## Safety
Do not invent domain rules. Mark uncertain semantics and get owner confirmation before encoding them.
