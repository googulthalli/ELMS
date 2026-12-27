---
name: constraint-optimization
description: Model scheduling, routing, allocation, packing or assignment as explicit variables, objectives and constraints; use a suitable solver only when warranted.
license: MIT
metadata:
  version: "1.0.0"
  profile: specialist
  category: mathematics
  risk: safe
---

# Constraint Optimization

## When to Use
- Scheduling, routing, assignment, allocation, packing, timetabling or combinatorial planning.
- Manual/greedy approaches are inadequate or feasibility/objective trade-offs must be measured.

## When Not to Use
- Simple arithmetic or deterministic rules with an obvious direct solution.

## Procedure
1. Define owner, objective, constraints, horizon and acceptable approximation.
2. Identify variables, domains, units, objective and hard/soft constraints.
3. Validate data, missing values, duplicates, units and impossible bounds.
4. Select a proportionate method: direct algorithm, LP/MIP, constraint programming, SAT/SMT, heuristic or simulation. Do not add a solver prematurely.
5. Record assumptions, relaxations, weights and tie-breaking.
6. Test small instances with independently computed expected results.
7. Apply explicit solver time/memory limits and record optimal, feasible, infeasible, unknown, timeout or error. Never call feasible optimal.
8. Independently validate each result against constraints and recompute the objective.
9. Run sensitivity scenarios for important inputs.

## Verification
Feasibility, objective, units, tolerances, edge cases, solver status and optimality gap must be checked/reported.

## Outputs
Model, variables, constraints, objective, validation, solver/version, result status, independent checks and limitations.

## Human Boundary
Domain owner validates formulation. Solver output does not override legal, safety or operational judgment.
