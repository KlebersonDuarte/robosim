from dataclasses import dataclass


@dataclass
class Grid:
    width: int
    height: int
    blocked: set[tuple[int, int]]

    def in_bounds(self, cell: tuple[int, int]) -> bool:
        x, y = cell
        return 0 <= x < self.width and 0 <= y < self.height

    def passable(self, cell: tuple[int, int]) -> bool:
        return cell not in self.blocked

    def neighbors(self, cell: tuple[int, int]):
        x, y = cell
        for next_cell in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if self.in_bounds(next_cell) and self.passable(next_cell):
                yield next_cell
