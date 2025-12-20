# simple_map_coloring.py
# Requires: csp.py (AIMA-style) in the same folder or on PYTHONPATH
# CUDA note: not relevant here. No API keys used.

from csp import (
    CSP, parse_neighbors,
    first_unassigned_variable, unordered_domain_values, no_inference,
    mrv, lcv, mac
)

# Constraint: adjacent regions must differ
def different_values_constraint(A, a, B, b):
    return a != b

def MapColoringCSP(colors, neighbors):
    """
    Minimal wrapper to create a CSP instance for map coloring.
    colors: e.g. 'RGB' or ['R','G','B']
    neighbors: dict {'WA': ['NT','SA'], ...} or neighbor-string for parse_neighbors
    """
    # normalize colors -> list
    if isinstance(colors, str):
        # allow 'R G B' or 'RGB'
        colors = [c for c in colors if not c.isspace()]
    else:
        colors = list(colors)

    # normalize neighbors -> dict
    if isinstance(neighbors, str):
        neighbors = parse_neighbors(neighbors)

    variables = list(neighbors.keys())
    domains = {v: list(colors) for v in variables}
    return CSP(variables, domains, neighbors, different_values_constraint)

# Australia map (as in the practicum)
neighbors = {
    'WA':  ['NT', 'SA'],
    'NT':  ['WA', 'SA', 'Q'],
    'SA':  ['WA', 'NT', 'Q', 'NSW', 'V'],
    'Q':   ['NT', 'SA', 'NSW'],
    'NSW': ['Q', 'SA', 'V'],
    'V':   ['SA', 'NSW'],
    'T':   []  # Tasmania has no land neighbors
}

# Build problem AFTER neighbors is defined
coloring_problem = MapColoringCSP('RGB', neighbors)

def backtracking_search(
    csp,
    select_unassigned_variable=first_unassigned_variable,
    order_domain_values=unordered_domain_values,
    inference=no_inference
):
    """
    Simple backtracking with pluggable heuristics.
    NOTE: signature order matches AIMA:
      - select_unassigned_variable(assignment, csp)
      - order_domain_values(var, assignment, csp)
      - inference(csp, var, value, assignment, removals)
    """
    def backtrack(assignment):
        # goal test
        if len(assignment) == len(csp.variables):
            return assignment

        # choose variable (MRV by default when passed below)
        var = select_unassigned_variable(assignment, csp)

        # try values (LCV by default when passed below)
        for value in order_domain_values(var, assignment, csp):
            if csp.nconflicts(var, value, assignment) == 0:
                csp.assign(var, value, assignment)
                removals = csp.suppose(var, value)
                if inference(csp, var, value, assignment, removals):
                    result = backtrack(assignment)
                    if result is not None:
                        return result
                csp.restore(removals)
                csp.unassign(var, assignment)
        return None

    result = backtrack({})
    assert result is None or csp.goal_test(result)
    return result

if __name__ == "__main__":
    result = backtracking_search(
        coloring_problem,
        select_unassigned_variable=mrv,
        order_domain_values=lcv,
        inference=mac
    )
    print(result)
