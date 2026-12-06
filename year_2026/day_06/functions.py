GREEN = "\033[32m"
GREEN_BOLD = "\033[1;32m"
RED = "\033[31m"
RESET = "\033[0m"


import math
from collections import Counter, defaultdict, deque


class LightGrid:
    def __init__(self, inputs: str) -> None:
        self.grid, self.corners = self.parse_inputs(inputs)

    @staticmethod
    def parse_inputs(inputs: str) -> tuple[dict[str, list[str]], list[str]]:
        grid = defaultdict(list)
        for line in inputs.splitlines():
            source, targets = line.split("-")
            for target in targets.split(","):
                grid[source].append(target)
                grid[target].append(source)

        corners = [y for y, x in grid.items() if len(x) == 2]

        return grid, corners

    def analyze_grid(self) -> None:
        neighbor_counts = [len(x) for x in self.grid.values()]
        c = Counter(neighbor_counts)

        max_id = max(int(x) for x in self.grid)
        min_id = min(int(x) for x in self.grid)
        nodes = len(self.grid.keys())

        print(f"\tNeighbor counts: {c}")
        print(f"\tMax ID: {max_id}, min ID: {min_id}")
        print(f"\tNodes: {nodes}")
        duplicates = {k: v for k, v in self.grid.items() if len(v) != len(set(v))}
        print(f"\tNodes with duplicates: {duplicates}")

    def calculate_distances(self, source: str) -> dict[str, float]:

        q = deque([(source, 0)])
        distances = defaultdict(lambda: math.inf)

        while q:
            node, distance = q.popleft()
            # print(f"Visiting node {node} with distance {distance}")
            if distance >= distances[node]:
                # print(f"\tAlready been in this one with shorter or same distance ({distances[node]})")
                continue
            # print(f"\tAdding shorter distance {distance} (formerly {distances[node]})")
            distances[node] = distance
            # useless_queue_items = [x for x in q if x[0] == node and x[1] >= distance]
            # print(f"There are {len(useless_queue_items)} in the queue.")
            for n in self.grid[node]:
                q.append((n, distance + 1))

        # print(distances)
        return distances

    def find_center(self) -> str:
        distances = []
        for corner in self.corners:
            d = self.calculate_distances(corner)
            distances.append(d)

        all_distances = defaultdict(list)
        for node in distances[0]:
            for d in distances:
                all_distances[node].append(d[node])

        unique_distances = {k: list(set(v)) for k, v in all_distances.items()}

        same_distances = {k: v for k, v in unique_distances.items() if len(v) == 1}
        center_node = next(iter(same_distances.keys()))

        print(f"Same distances: {same_distances}, center node: {center_node}")

        return center_node

    def build_matrix(self):
        parsed_grid = []
        already_places = []

        grid_size = int(math.sqrt(len(self.grid.keys())))
        # print(f"Grid size: {grid_size}")

        starter_node = None
        first_row = True
        for _ in range(grid_size - 1):  # rows
            row = []

            # find first node
            if starter_node is None:
                starter_node = self.corners[0]
            else:
                starter_node = {
                    k: v
                    for k, v in self.grid.items()
                    if starter_node in v
                    and len([x for x in v if x not in already_places]) == 2
                    and k not in already_places
                }
                starter_node = next(iter(starter_node.keys()))
            # print(f"New starter node: {starter_node}")
            row.append(starter_node)
            already_places.append(starter_node)
            last_node = starter_node
            for i in range(grid_size - 2):  # column
                # previous_last_node = last_node
                last_node = {
                    k: v
                    for k, v in self.grid.items()
                    if last_node in v
                    and len([x for x in v if x not in already_places]) == 2
                    and len([x for x in v if x in already_places])
                    == (2 if not first_row else 1)
                    and k not in already_places
                }
                # if len(last_node) < 1:
                #     print(previous_last_node, last_node)
                #     print(f"460 (previous): {self.grid['460']}")
                #     print([(x, x in already_places) for x in self.grid["460"]])
                #     print(f"306 (possible next): {self.grid['306']}")
                #     print(f"1674 (possible next): {self.grid['1674']}")
                # if len(last_node) != 1:
                #     print("!!!!!!!!!!!!!!!!!!")
                #     print(f"\t{already_places}")
                #     print(f"\t{self.grid[previous_last_node]}")
                #     print(f"\t{last_node}")
                #     # print(f"460 (previous): {self.grid['460']}")
                #     # print([(x, x in already_places) for x in self.grid["460"]])
                #     # print(f"306 (possible next): {self.grid['306']}")
                #     # print(f"1674 (possible next): {self.grid['1674']}")
                last_node = next(iter(last_node))
                already_places.append(last_node)
                # print(f"{i + 2} Node {last_node} added")
                row.append(last_node)

            # last node of row
            last_node = {
                k: v
                for k, v in self.grid.items()
                if last_node in v
                and len([x for x in v if x not in already_places]) == 1
                and k not in already_places
            }
            last_node = next(iter(last_node))
            already_places.append(last_node)
            # print(f"Node {last_node} added as last in row")
            row.append(last_node)
            first_row = False

            parsed_grid.append(row)

        # last row
        # print("Now last row")
        row = []

        starter_node = {
            k: v
            for k, v in self.grid.items()
            if starter_node in v
            and len([x for x in v if x not in already_places]) == 1
            and k not in already_places
        }
        starter_node = next(iter(starter_node.keys()))
        # print(f"New starter node for last row: {starter_node}")
        row.append(starter_node)
        already_places.append(starter_node)
        last_node = starter_node
        for _ in range(grid_size - 2):  # column
            last_node = {
                k: v
                for k, v in self.grid.items()
                if last_node in v
                and len([x for x in v if x not in already_places]) == 1
                and k not in already_places
            }
            last_node = next(iter(last_node))
            already_places.append(last_node)
            # print(f"Node {last_node} added")
            row.append(last_node)

        # last node of row
        last_node = {
            k: v
            for k, v in self.grid.items()
            if last_node in v
            and len([x for x in v if x not in already_places]) == 0
            and k not in already_places
        }
        last_node = next(iter(last_node))
        already_places.append(last_node)
        # print(f"Node {last_node} added as last in row")
        row.append(last_node)

        parsed_grid.append(row)

        # print(parsed_grid)

        # print(parsed_grid)
        # print(transposed_grid)

        self.matrix = parsed_grid

    @staticmethod
    def rotate_matrix(matrix: list[list[str]]) -> list[list[str]]:
        dim = len(matrix[0])
        new = [["x"] * dim for _ in range(dim)]

        for i in range(dim):
            for j in range(dim):
                new[i][dim - j - 1] = matrix[j][i]

        return new

    @staticmethod
    def transpose_grid(parsed_grid: list[list[str]]):
        transposed_grid = [
            [parsed_grid[i][j] for i, _ in enumerate(jj)]
            for j, jj in enumerate(parsed_grid)
        ]

        return transposed_grid

    def get_point_coords(self, node: str, grid: list[list[str]]) -> tuple[int, int]:
        anchor_coords = [(j.index(node), i) for i, j in enumerate(grid) if node in j]
        coords = anchor_coords[0]
        return coords

    def find_coordinates(self, anchors: list[tuple[str, str, str]], target: str):
        for grid in [
            self.matrix,
            self.transpose_grid(self.matrix),
        ]:  # normal and transposed
            for _ in range(4):  # each possible rotation
                grid = self.rotate_matrix(grid)

                base_anchor, *base_anchor_coords = anchors[0]
                anchor_coords = self.get_point_coords(base_anchor, grid)
                # for row in grid:
                #     print(row)
                # print(f"Coords for anchor: {anchor_coords}")
                # print(self.matrix)

                x_offset = anchor_coords[0] - int(base_anchor_coords[0])
                y_offset = anchor_coords[1] - int(base_anchor_coords[1])

                # print(f"Offsets: {x_offset}, {y_offset}")
                # print(
                #     f"Anchor: {base_anchor}, {base_anchor_coords}, Coords: {base_anchor_coords}, New coords"
                # )

                matches = []
                for anchor in anchors[1:]:
                    coords = self.get_point_coords(anchor[0], grid)
                    new_coords = (
                        coords[0] - x_offset,
                        coords[1] - y_offset,
                    )
                    # print(
                    #     f"Anchor: {anchor}, Coords: {coords}, New coords: {new_coords}"
                    # )

                    if (
                        int(anchor[1]) == new_coords[0]
                        and int(anchor[2]) == new_coords[1]
                    ):
                        # print("\tFound match!")
                        matches.append(True)
                    else:
                        matches.append(False)

                if all(matches):
                    # print("\tFound correct coordination!")
                    target_coords = self.get_point_coords(target, grid)
                    target_new_coords = (
                        target_coords[0] - (x_offset),
                        target_coords[1] - (y_offset),
                    )

                    # print(f"\tNew correct coords: {target_new_coords}")
                    return target_new_coords
