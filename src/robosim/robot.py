from dataclasses import dataclass

from robosim.astar import find_path
from robosim.grid import Grid


@dataclass
class Robot:
    position: tuple[int, int]
    path: list[tuple[int, int]]
    goal: tuple[int, int] | None = None

    def plan(self, grid: Grid, goal: tuple[int, int]) -> bool:
        path = find_path(grid, self.position, goal)
        self.goal = goal
        self.path = path[1:] if path else []
        return path is not None

    def step(self) -> None:
        if self.path:
            self.position = self.path.pop(0)
