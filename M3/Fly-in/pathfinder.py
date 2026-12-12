import heapq
from graph import Graph
from zones import Zone, ZoneTypes, Connection
from error import Error


class PathFinder():
    """Find paths from the start zone to the end zone of a graph."""
    def __init__(self, graph: Graph,
                 penalties: dict[Connection, int] | None = None) -> None:
        self.graph = graph

        if penalties is None:
            penalties = {}

    def shortest_path(
            self,
            penalties: dict[Connection, int] | None = None) -> list[Zone]:
        """Get the cheapest path from the start to the end."""
# The penalties add extra cost to some connections,
# so the search moves away from them.

        if penalties is None:
            penalties = {}

        start: Zone = self.graph.get_start()
        end: Zone = self.graph.get_end()
        cost: dict[str, int] = {}
        came_from: dict[str, str] = {}
        queue: list[tuple[int, str]] = []
        path: list[Zone] = []

        cost[start.name] = 0
        heapq.heappush(queue, (0, start.name))

        scale: int = len(self.graph.zones) + 1
        while queue:
            current_cost, current_name = heapq.heappop(queue)
            if current_cost > cost[current_name]:
                continue
            if current_name == end.name:
                break
            for neig in self.graph.get_neighbors(current_name):
                connection: Connection = self.graph.get_connection(
                    current_name, neig.name)
                extra: int = penalties.get(connection, 0)
                tie: int = 0 if neig.zone_type == ZoneTypes.PRIORITY else 1
                new_cost = (current_cost
                            + (neig.zone_type.cost() + extra) * scale
                            + tie)
                if neig.name not in cost or new_cost < cost[neig.name]:
                    cost[neig.name] = new_cost
                    came_from[neig.name] = current_name
                    heapq.heappush(queue, (new_cost, neig.name))
        if end.name not in came_from:
            raise Error("No path to the end")

        path.append(self.graph.get_zone(current_name))
        while current_name != start.name:
            current_name = came_from[current_name]
            path.append(self.graph.get_zone(current_name))
        path.reverse()
        return path

    def penalize(self, path: list[Zone],
                 penalties: dict[Connection, int]) -> None:
        """Add 1 to the penalty of every connection used by the path."""

        for i in range(len(path) - 1):
            connection: Connection = self.graph.get_connection(
                path[i].name, path[i + 1].name)
            penalties[connection] = penalties.get(connection, 0) + 1

    def find_paths(self, max_paths: int) -> list[list[Zone]]:
        """Find several different paths from the start to the end."""

        paths: list[list[Zone]] = []
        penalties: dict[Connection, int] = {}

        for _ in range(max_paths * 3):
            if len(paths) == max_paths:
                break
            path: list[Zone] = self.shortest_path(penalties)
            if path not in paths:
                paths.append(path)
            self.penalize(path, penalties)
        return paths

    def path_cost(self, path: list[Zone]) -> int:
        """Get the turns a drone needs to follow the path without waiting."""

        total: int = 0
        for zone in path[1:]:
            total += zone.zone_type.cost()
        return total

    def assign_paths(self, paths: list[list[Zone]],
                     nb_drones: int) -> list[list[Zone]]:
        """Choose for every drone the path where it would arrive first."""

        costs: list[int] = [self.path_cost(p) for p in paths]
        assigned: list[int] = [0] * len(paths)
        result: list[list[Zone]] = []

        for _ in range(nb_drones):
            best: int = 0
            for i in range(1, len(paths)):
                if costs[i] + assigned[i] < costs[best] + assigned[best]:
                    best = i
            assigned[best] += 1
            result.append(paths[best])
        return result
