from mazegen import MazeGenerator


def output(maze: MazeGenerator):
    total_maze: str = ""
    for row in maze.maze:
        to_print1: list[str] = []
        to_print2: list[str] = []
        for column in row:
            if column == 15:
                to_print1.append("████")
                to_print2.append("█  █")
        total_maze = (
            total_maze + "".join(to_print1) + "\n" + "".join(to_print2) + "\n"
        )
    print(total_maze)
