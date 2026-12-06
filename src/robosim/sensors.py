from robosim.grid import Grid


def axis_distances(grid: Grid, cell: tuple[int, int], max_range: int = 8) -> dict[str, int]:
    """Sensores simplificados: distância em células até parede/obstáculo nos quatro eixos."""
    x, y = cell
    directions = {"direita": (1, 0), "esquerda": (-1, 0), "baixo": (0, 1), "cima": (0, -1)}
    result = {}
    for name, (dx, dy) in directions.items():
        distance = max_range
        for step in range(1, max_range + 1):
            probe = (x + dx * step, y + dy * step)
            if not grid.in_bounds(probe) or not grid.passable(probe):
                distance = step - 1
                break
        result[name] = distance
    return result
