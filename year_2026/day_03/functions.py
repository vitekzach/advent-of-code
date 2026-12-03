TO_PRINT = True
GREEN = "\033[32m"
GREEN_BOLD = "\033[1;32m"
RESET = "\033[0m"


class ForestAnalyzer:
    def __init__(
        self,
        forest: str,
        tree: str = "#",
        empty_space: str = ".",
    ):
        self.input = forest
        self.tree = "#"
        self.empty_space = "."
        self.highlight_color = GREEN_BOLD
        self.parse_forest_map()

    def parse_forest_map(self) -> None:
        # parsed = []
        # lenghts = []
        # for row in self.forest.split(r"\n"):
        #     parsed.append([1 if x == self.tree else 0 for x in row])
        #     lenghts.append(len(row))
        self.forest = [x for x in self.input.split(r"\n")]
        self.forest = self.input.splitlines()

        self.max_square = min(len(self.forest[0]), len(self.forest))
        self.rows = len(self.forest)
        self.columns = len(self.forest[0])

    def print_row(self, row: str, special_idxs: list[int] | None = None) -> None:
        if special_idxs is None:
            special_idxs = []
        for i, x in enumerate(row):
            color = self.highlight_color if i in special_idxs else ""
            print(f"{color}{x}{RESET}", end="")
        print()

    def print_map(self, special_highlights: list[list[int]] | None = None) -> None:
        for j, row in enumerate(self.forest):
            if special_highlights is not None:
                self.print_row(row, [x[0] for x in special_highlights if x[1] == j])
            else:
                self.print_row(row)

    def find_squares(self, include_rotation: bool = False) -> int:

        self.found_squares = []
        for size in range(2, self.max_square + 1):
            # print(f"Finding square of size {size}")
            if include_rotation:
                max_rotation = size
            else:
                max_rotation = 0

            for j in range(self.rows - size + 1):
                for i in range(self.columns - size + 1):
                    for rotation in range(-max_rotation, max_rotation + 1):
                        i_coords = [
                            i,
                            i + size - 1,
                            i - rotation,
                            i + size - 1 - rotation,
                        ]
                        j_coords = [
                            j,
                            j + rotation,
                            j + size - 1,
                            j + size - 1 + rotation,
                        ]

                        tl, tr, bl, br = zip(i_coords, j_coords)
                        corners = [tl, tr, bl, br]
                        corners.sort()
                        square_repr = f"{corners}"
                        # print(
                        #     f"Trying square {square_repr} of size {size}, and rotation {rotation}"
                        # )

                        i_coords_inside = [
                            0 <= i_coord < self.columns for i_coord in i_coords
                        ]
                        j_coords_inside = [
                            0 <= j_coord < self.rows for j_coord in j_coords
                        ]
                        if not(all(i_coords_inside) and all(j_coords_inside)):
                            # print(f"{square_repr} outside map")
                            continue

                        if all(
                            (
                                self.forest[tl[1]][tl[0]] == self.tree,
                                self.forest[tr[1]][tr[0]] == self.tree,
                                self.forest[bl[1]][bl[0]] == self.tree,
                                self.forest[br[1]][br[0]] == self.tree,
                            )
                        ):
                            # print("Found a square!")
                            # self.print_map([tl, tr, bl, br])
                            self.found_squares.append(square_repr)

        self.found_squares_set = set(self.found_squares)
        self.found_squares_count = len(self.found_squares_set)
        # print(found_squares_set)

        # print(f"Found {found_squares} squares")

        return self.found_squares_count
