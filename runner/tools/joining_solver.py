"""The structured joining solver: prefix extension under a compressor.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

docs/infrastructure-documents/proofs/v4-the-joining-solver.md
is the page this module serves. The construction arrived in
the project's P versus NP discussion by email on 23 November
2026: extend a formula's prefixes variable by variable, keep
the retained list small with a compressor, and hold the
compressor to a contract, that some prefix in the list
before compression can be completed to a satisfying
assignment exactly when some prefix in the list after
compression can. docs/infrastructure-documents/proofs/
properties.md states the conditional consequence as its
Theorem 4. This module is the research artifact the
completion checklist's item 23 asked for: the construction
embodied, small enough to check at every round.

Representation, specified completely:

- Variables are the integers 1 to n. A literal is a nonzero
  integer: v means variable v is true, and -v means it is
  false.
- A clause is a tuple of literals. A formula is a tuple of
  clauses. A clause is satisfied by an assignment when at
  least 1 of its literals is true under it, and falsified
  when every 1 of its literals is false.
- A prefix is a tuple of values, 0 or 1, for an initial
  segment of a fixed variable order: prefix[i] is the value
  of order[i].

The solver works in rounds, 1 per variable: extend each
retained prefix by 0 and by 1, then compress the extended
list. Completability is decided by exhaustive search over
the unread variables, with pruning, so this module is an
instrument for small instances: it checks the contract at
every round rather than assuming it, and it is not a solver
for large ones.

Compressors:

- exact_compress keeps 1 representative per distinct
  residual key, first occurrence winning. Prefixes with the
  same residual key have the same completions, so it keeps
  the contract. It promises no size.
- keep_first(w) returns a compressor that keeps only the
  first w prefixes of the extended list. It promises a size
  and nothing else.

solve() returns a Result: the verdict, a satisfying prefix
when the verdict is satisfiable, and 1 Round record per
variable, holding the round's sizes before and after
compression and whether the contract held at that round.

The drop checker: check_drop_2cnf() decides the stronger
drop rule at a 2-CNF cut. A dropped residual is the shared
suffix formula plus its own suffix units, and each kept
residual is the shared formula plus its units. The drop is
safe exactly when the dropped residual implies the
disjunction of the kept residuals. The checker returns
SAFE, UNSAFE with a concrete missed suffix that it has
independently evaluated, or UNKNOWN when its capped
clique search runs out of nodes. Its supposition and
record stand in docs/infrastructure-documents/proofs/
joining-solver-drop-checker-supposition-2026-12-02.md.
"""

from __future__ import annotations

from dataclasses import dataclass

DEAD = ("dead",)


def _clause_open(clause, assigned):
    """The state of 1 clause under a partial assignment.

    assigned maps variable to value. Returns None when the
    clause is satisfied, the DEAD marker when every literal
    is false, and otherwise the frozenset of the literals
    whose variables are not yet assigned.
    """
    open_lits = []
    for lit in clause:
        var = abs(lit)
        if var in assigned:
            if (assigned[var] == 1) == (lit > 0):
                return None
        else:
            open_lits.append(lit)
    if not open_lits:
        return DEAD
    return frozenset(open_lits)


def residual_key(clauses, order, prefix):
    """A hashable key for the residual of a prefix.

    2 prefixes with the same key have the same completions:
    the assignments to the unread variables that satisfy
    every clause under each. A prefix with a falsified
    clause has the DEAD key, the empty residual.
    """
    assigned = dict(zip(order[: len(prefix)], prefix))
    key = []
    for clause in clauses:
        state = _clause_open(clause, assigned)
        if state is DEAD:
            return DEAD
        key.append(state)
    return tuple(key)


def _falsified(clause, assigned):
    """Whether every literal of the clause is assigned and
    false under the partial assignment."""
    for lit in clause:
        var = abs(lit)
        if var not in assigned:
            return False
        if (assigned[var] == 1) == (lit > 0):
            return False
    return True


def extendible(clauses, order, prefix):
    """Whether some completion of the prefix satisfies
    every clause, decided by search over the unread
    variables, pruning any branch that falsifies a clause.
    """
    assigned = dict(zip(order[: len(prefix)], prefix))
    rest = order[len(prefix):]

    def search(i):
        for clause in clauses:
            if _falsified(clause, assigned):
                return False
        if i == len(rest):
            return True
        var = rest[i]
        for value in (0, 1):
            assigned[var] = value
            if search(i + 1):
                return True
            del assigned[var]
        return False

    return search(0)


def satisfies(clauses, order, full_prefix):
    """Whether a complete prefix satisfies every clause."""
    assigned = dict(zip(order, full_prefix))
    return all(
        _clause_open(clause, assigned) is None for clause in clauses
    )


def verdict_brute_force(clauses, order):
    """The satisfiability verdict by full enumeration."""
    return extendible(clauses, order, ())


def _some_extendible(clauses, order, prefixes):
    return any(extendible(clauses, order, p) for p in prefixes)


def contract_holds(clauses, order, before, after):
    """The compressor contract between 2 lists of prefixes
    of the same length: some prefix in before can be
    completed exactly when some prefix in after can.
    """
    return _some_extendible(clauses, order, before) == _some_extendible(
        clauses, order, after
    )


def exact_compress(clauses, order, prefixes):
    """1 representative per distinct residual key, first
    occurrence winning, order preserved."""
    seen = set()
    kept = []
    for prefix in prefixes:
        key = residual_key(clauses, order, prefix)
        if key not in seen:
            seen.add(key)
            kept.append(prefix)
    return kept


def keep_first(width):
    """A compressor keeping only the first width prefixes
    of the extended list, in generation order."""

    def compress(clauses, order, prefixes):
        return list(prefixes[:width])

    return compress


@dataclass
class Round:
    variable: int
    before: int
    after: int
    contract: bool


@dataclass
class Result:
    verdict: bool
    witness: tuple | None
    rounds: list


def solve(clauses, order, compress):
    """Run the joining solver on a formula under an order
    with a compressor, checking the contract at every round.

    compress is called as compress(clauses, order, prefixes)
    and returns the retained list.
    """
    prefixes = [()]
    rounds = []
    for var in order:
        extended = []
        for prefix in prefixes:
            extended.append(prefix + (0,))
            extended.append(prefix + (1,))
        kept = compress(clauses, order, extended)
        rounds.append(
            Round(
                variable=var,
                before=len(extended),
                after=len(kept),
                contract=contract_holds(
                    clauses, order, extended, kept
                ),
            )
        )
        prefixes = kept
    witness = None
    for prefix in prefixes:
        if satisfies(clauses, order, prefix):
            witness = prefix
            break
    return Result(
        verdict=witness is not None, witness=witness, rounds=rounds
    )


# ----------------------------------------------------------------
# The exact 2-CNF drop checker.
#
# At a cut, every residual in view is the shared suffix
# formula B plus a conjunction of its own suffix units. The
# dropped residual has units U_D and kept residual i has
# units U_i. The drop is safe exactly when every assignment
# satisfying B and U_D also satisfies B and U_i for some i.
# An assignment satisfying B and U_D while falsifying at
# least 1 unit of every kept row is a missed suffix, and
# the drop is unsafe exactly when a missed suffix exists.


def _validate_literal(lit, where):
    if isinstance(lit, bool) or not isinstance(lit, int):
        raise ValueError(
            "literal in %s is not an integer: %r" % (where, lit))
    if lit == 0:
        raise ValueError("literal in %s is zero" % where)
    return lit


def _validate_units(units, where):
    if isinstance(units, (str, bytes)):
        raise ValueError("%s is not a list of literals" % where)
    try:
        items = list(units)
    except TypeError:
        raise ValueError(
            "%s is not a list of literals" % where) from None
    return tuple(
        _validate_literal(lit, where) for lit in items)


def _validate_base_clause(clause):
    if isinstance(clause, (str, bytes)):
        raise ValueError("base clause is not a list of literals")
    try:
        items = list(clause)
    except TypeError:
        raise ValueError(
            "base clause is not a list of literals") from None
    if len(items) > 2:
        raise ValueError(
            "base clause wider than 2 literals is out of scope "
            "for the 2-CNF drop checker: %r" % (tuple(items),))
    return tuple(
        _validate_literal(lit, "base clause") for lit in items)


def _literal_index(lit, var_position):
    position = var_position[abs(lit)]
    return 2 * position + (1 if lit > 0 else 0)


def _two_sat_satisfiable(clauses, variables):
    """Exact 2-SAT by implication graph and strongly
    connected components. clauses holds tuples of length
    at most 2; an empty clause is unsatisfiable and a
    tautological clause is ignored by the graph itself.
    """
    var_position = {var: i for i, var in enumerate(variables)}
    size = 2 * len(variables)
    graph = [[] for _ in range(size)]
    reverse = [[] for _ in range(size)]

    def add_edge(a, b):
        graph[a].append(b)
        reverse[b].append(a)

    for clause in clauses:
        if len(clause) == 0:
            return False
        if len(clause) == 1:
            lit = clause[0]
            add_edge(
                _literal_index(-lit, var_position),
                _literal_index(lit, var_position))
        else:
            a, b = clause
            add_edge(
                _literal_index(-a, var_position),
                _literal_index(b, var_position))
            add_edge(
                _literal_index(-b, var_position),
                _literal_index(a, var_position))

    visited = [False] * size
    finish_order = []
    for start in range(size):
        if visited[start]:
            continue
        stack = [(start, 0)]
        visited[start] = True
        while stack:
            node, child = stack[-1]
            if child < len(graph[node]):
                stack[-1] = (node, child + 1)
                nxt = graph[node][child]
                if not visited[nxt]:
                    visited[nxt] = True
                    stack.append((nxt, 0))
            else:
                finish_order.append(node)
                stack.pop()

    component = [-1] * size
    label = 0
    for start in reversed(finish_order):
        if component[start] != -1:
            continue
        stack = [start]
        component[start] = label
        while stack:
            node = stack.pop()
            for nxt in reverse[node]:
                if component[nxt] == -1:
                    component[nxt] = label
                    stack.append(nxt)
        label += 1

    for var in variables:
        position = var_position[var]
        if component[2 * position] == component[2 * position + 1]:
            return False
    return True


def _two_sat_model(clauses, variables):
    """A satisfying assignment for a satisfiable 2-CNF, or
    None. Built 1 variable at a time with the satisfiability
    check above as the oracle, then verified clause by
    clause before it is handed back.
    """
    working = list(clauses)
    assignment = {}
    for var in variables:
        working.append((-var,))
        if _two_sat_satisfiable(working, variables):
            assignment[var] = 0
        else:
            working[-1] = (var,)
            if not _two_sat_satisfiable(working, variables):
                return None
            assignment[var] = 1
    for clause in clauses:
        if not any(
            (assignment[abs(lit)] == 1) == (lit > 0)
            for lit in clause
        ):
            return None
    return assignment


def _literal_true(lit, assignment):
    return (assignment[abs(lit)] == 1) == (lit > 0)


def verify_drop_witness(
        base_clauses, dropped_units, kept_unit_rows, assignment):
    """Independent evaluation of a claimed missed suffix.

    Returns True exactly when the assignment covers every
    variable named by the inputs, satisfies the shared
    suffix formula and every dropped unit, and falsifies
    at least 1 unit of every kept row.
    """
    base = tuple(_validate_base_clause(c) for c in base_clauses)
    dropped = _validate_units(dropped_units, "dropped units")
    rows = tuple(
        _validate_units(row, "kept row") for row in kept_unit_rows)
    variables = set()
    for clause in base:
        variables.update(abs(lit) for lit in clause)
    variables.update(abs(lit) for lit in dropped)
    for row in rows:
        variables.update(abs(lit) for lit in row)
    if not isinstance(assignment, dict):
        return False
    for var in variables:
        if assignment.get(var) not in (0, 1):
            return False
        if isinstance(assignment.get(var), bool):
            return False
    for clause in base:
        if len(clause) == 0:
            return False
        if not any(_literal_true(lit, assignment) for lit in clause):
            return False
    if not all(_literal_true(lit, assignment) for lit in dropped):
        return False
    for row in rows:
        if all(_literal_true(lit, assignment) for lit in row):
            return False
    return True


@dataclass
class DropCheck:
    verdict: str
    witness: dict | None
    wide_rows: int
    search_nodes: int


def check_drop_2cnf(
        base_clauses, dropped_units, kept_unit_rows,
        max_search_nodes=100000):
    """Decide the stronger drop rule at a 2-CNF cut.

    base_clauses is the shared suffix formula: an iterable
    of clauses, each an iterable of at most 2 literals.
    dropped_units is an iterable of literals, the dropped
    residual's own units. kept_unit_rows is an iterable of
    iterables of literals, 1 per kept residual.

    Returns a DropCheck. The verdict is SAFE when the
    dropped residual implies the disjunction of the kept
    residuals, UNSAFE when a missed suffix exists (witness
    then holds that suffix as a dict from variable to
    value, independently evaluated before it is returned),
    and UNKNOWN when the clique search passes
    max_search_nodes. Input outside the scope above raises
    ValueError.
    """
    if isinstance(max_search_nodes, bool) or not isinstance(
            max_search_nodes, int):
        raise ValueError("max_search_nodes is not an integer")
    if max_search_nodes < 1:
        raise ValueError("max_search_nodes is not positive")
    if isinstance(base_clauses, (str, bytes)):
        raise ValueError("base clauses are not a list of clauses")
    try:
        base = tuple(
            _validate_base_clause(c) for c in base_clauses)
    except TypeError:
        raise ValueError(
            "base clauses are not a list of clauses") from None
    dropped = _validate_units(dropped_units, "dropped units")
    if isinstance(kept_unit_rows, (str, bytes)):
        raise ValueError("kept rows are not a list of rows")
    try:
        rows_in = list(kept_unit_rows)
    except TypeError:
        raise ValueError(
            "kept rows are not a list of rows") from None
    rows = tuple(
        _validate_units(row, "kept row") for row in rows_in)

    variables = set()
    for clause in base:
        variables.update(abs(lit) for lit in clause)
    variables.update(abs(lit) for lit in dropped)
    for row in rows:
        variables.update(abs(lit) for lit in row)
    variables = sorted(variables)
    base_list = list(base)

    def satisfiable(extra_clauses):
        return _two_sat_satisfiable(
            base_list + list(extra_clauses), variables)

    dropped_clauses = [(lit,) for lit in dropped]

    # A dead dropped residual implies anything.
    if not satisfiable(dropped_clauses):
        return DropCheck("SAFE", None, 0, 0)

    # Drop already dead kept rows; a row with no units at
    # all covers every suffix, so the drop is safe at once.
    live_rows = []
    for row in rows:
        if not satisfiable([(lit,) for lit in row]):
            continue
        if len(row) == 0:
            return DropCheck("SAFE", None, 0, 0)
        live_rows.append(row)

    if not live_rows:
        witness = _two_sat_model(
            base_list + dropped_clauses, variables)
        if witness is None or not verify_drop_witness(
                base, dropped, rows, witness):
            raise RuntimeError(
                "drop checker built an invalid witness")
        return DropCheck("UNSAFE", witness, 0, 0)

    dropped_assignment = {}
    for lit in dropped:
        dropped_assignment[abs(lit)] = 1 if lit > 0 else 0

    working = base_list + dropped_clauses
    wide = []
    for row in live_rows:
        avoidance = []
        escaped = False
        for unit in row:
            var = abs(unit)
            if var in dropped_assignment:
                if _literal_true(unit, dropped_assignment):
                    continue
                escaped = True
                break
            negated = -unit
            if negated not in avoidance:
                avoidance.append(negated)
        if escaped:
            continue
        if not avoidance:
            return DropCheck("SAFE", None, 0, 0)
        if len(avoidance) <= 2:
            working.append(tuple(avoidance))
        else:
            wide.append(tuple(avoidance))

    if not _two_sat_satisfiable(working, variables):
        return DropCheck("SAFE", None, len(wide), 0)

    if not wide:
        witness = _two_sat_model(working, variables)
        if witness is None or not verify_drop_witness(
                base, dropped, rows, witness):
            raise RuntimeError(
                "drop checker built an invalid witness")
        return DropCheck("UNSAFE", witness, 0, 0)

    parts = []
    for clause in wide:
        vertices = [
            lit for lit in clause
            if _two_sat_satisfiable(working + [(lit,)], variables)
        ]
        if not vertices:
            return DropCheck("SAFE", None, len(wide), 0)
        parts.append(vertices)
    order = sorted(range(len(parts)), key=lambda i: len(parts[i]))
    parts = [parts[i] for i in order]

    pair_cache = {}

    def pair_feasible(a, b):
        key = (a, b)
        if key not in pair_cache:
            pair_cache[key] = _two_sat_satisfiable(
                working + [(a,), (b,)], variables)
        return pair_cache[key]

    state = {"nodes": 0, "capped": False}
    chosen = []

    def search(part_index):
        if state["capped"]:
            return None
        state["nodes"] += 1
        if state["nodes"] > max_search_nodes:
            state["capped"] = True
            return None
        if part_index == len(parts):
            if not _two_sat_satisfiable(
                    working + [(lit,) for lit in chosen],
                    variables):
                return None
            witness = _two_sat_model(
                working + [(lit,) for lit in chosen], variables)
            if witness is None or not verify_drop_witness(
                    base, dropped, rows, witness):
                return None
            return witness
        for lit in parts[part_index]:
            if all(pair_feasible(lit, other) for other in chosen):
                chosen.append(lit)
                found = search(part_index + 1)
                if found is not None:
                    return found
                chosen.pop()
                if state["capped"]:
                    return None
        return None

    witness = search(0)
    if state["capped"]:
        return DropCheck(
            "UNKNOWN", None, len(wide), state["nodes"])
    if witness is not None:
        return DropCheck(
            "UNSAFE", witness, len(wide), state["nodes"])
    return DropCheck("SAFE", None, len(wide), state["nodes"])
