from itertools import combinations
from pysat.solvers import Solver


def getVariable(row, column, size):
    """Assign each grid cell with a unique, positive variable number"""
    return row * size + column + 1


def getNeighbours(row, column, size):
    """Get variables for neighbouring cells"""
    positions = (
        (row - 1, column),
        (row + 1, column),
        (row, column - 1),
        (row, column + 1),
    )

    variables = []
    for neighbour_row, neighbour_column in positions:
        if 0 <= neighbour_row < size and 0 <= neighbour_column < size: #ensure neighbour is not out of bounds
            variables.append(getVariable(neighbour_row, neighbour_column, size))

    return variables


def buildClauses(size):
    """Generates clauses to enforce 1,2-efficiency for every cell"""
    clauses = []

    for row in range(size):
        for column in range(size):
            cell = getVariable(row, column, size)
            neighbours = getNeighbours(row, column, size)

            # At most one neighbour can be in S 
            for first, second in combinations(neighbours, 2):
                clauses.append([-first, -second])

            # Cell is in S or at least one neighbour is in S.
            clauses.append([cell] + neighbours)

    return clauses


def enumerateSets(size):
    """Enumerate all 1,2-efficient sets for a given grid size through SAT solving"""
    solutions = []

    with Solver(name="g4", bootstrap_with=buildClauses(size)) as solver:
        while solver.solve(): #keep searching until no more exist
            model = solver.get_model()
            solutions.append(model)

            # ensure solver does not find a previously discovered solution again
            solver.add_clause([-variable for variable in model])

    return solutions

def canonical(model, size):
    """Find a canonical representation under grid symmetries"""
    selected = []

    for variable in model:
        if variable > 0:
            row, column = divmod(variable - 1, size)
            selected.append((row, column))

    transformations = []

    for _ in range(4):
        transformations.append(tuple(sorted(selected)))

        reflected = []
        for row, column in selected:
            reflected.append((row, size - 1 - column))

        transformations.append(tuple(sorted(reflected)))

        rotated = []
        for row, column in selected:
            rotated.append((column, size - 1 - row))

        selected = rotated

    return min(transformations)


def main():
    minSize = 8
    maxSize = 65
    get_isomorphism_classes = True

    
    for size in range(minSize, maxSize, 4):
        solutions = enumerateSets(size)
        if get_isomorphism_classes:
            isomorphism_classes = set()
            for solution in solutions:
                isomorphism_classes.add(canonical(solution, size))
            print(f"{size}x{size} Isomorphism Classes: {len(isomorphism_classes)}", flush=True)

        print(f"{size}x{size}: {len(solutions)}", flush=True)


if __name__ == "__main__":
    main()
