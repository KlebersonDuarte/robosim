from robosim.astar import find_path
from robosim.grid import Grid
from robosim.sensors import axis_distances


def test_finds_short_path():
    grid = Grid(5, 5, set())
    path = find_path(grid, (0, 0), (2, 0))
    assert path == [(0, 0), (1, 0), (2, 0)]


def test_routes_around_wall():
    grid = Grid(3, 3, {(1, 0)})
    path = find_path(grid, (0, 0), (2, 0))
    assert path is not None
    assert (1, 0) not in path
    assert path[0] == (0, 0) and path[-1] == (2, 0)


def test_sensor_sees_border():
    grid = Grid(5, 5, set())
    sensors = axis_distances(grid, (0, 0), max_range=4)
    assert sensors["esquerda"] == 0
    assert sensors["cima"] == 0
