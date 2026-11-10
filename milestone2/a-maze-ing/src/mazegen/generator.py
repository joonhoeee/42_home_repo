from collections.abc import Callable


class MazeGenerator:
    def __init__(
        self,
        width: int,
        height: int,
        entry: tuple,
        end: tuple,
        seed: int | None = None,
        perfect: bool = False,
    ):
        self.width = width
        self.height = height
        self.entry = entry
        self.exit = end
        self.seed = seed
        self.perfect = perfect
        self.maze: list[list[int]] = []

    def generate(
        self, on_step: Callable[[int, int], None] | None = None
    ) -> None:
        for y in range(self.height):
            row = []
            for x in range(self.width):
                row.append(15)
            self.maze.append(row)
