from mazegen import MazeGenerator
import display


def main() -> None:
    generator = MazeGenerator(2, 2, (0, 0), (19, 14), None)
    generator.generate()
    display.output(generator)


if __name__ == "__main__":
    main()
