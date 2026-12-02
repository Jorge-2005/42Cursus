import heapq
from graph import Graph
from zones import Zone
from error import Error


class PathFinder():
    """"""
    def __init__(self, graph: Graph) -> None:
        self.graph = graph

    def shortest_path(self) -> list[Zone]:
        start: Zone = self.graph.get_start()
        end: Zone = self.graph.get_end()
        cost: dict[str, int] = {}
        came_from: dict[str, str] = {}
        queue: list[tuple[int, str]] = []
        path: list[Zone] = []

        cost[start.name] = 0
        heapq.heappush(queue, (0, start.name))

        while queue:
            current_cost, current_name = heapq.heappop(queue)
            if current_cost > cost[current_name]:
                continue
            if current_name == end.name:
                break
            for neig in self.graph.get_neighbors(current_name):
                new_cost = current_cost + neig.zone_type.cost()
                if neig.name not in cost or new_cost < cost[neig.name]:
                    cost[neig.name] = new_cost
                    came_from[neig.name] = current_name
                    heapq.heappush(queue, (new_cost, neig.name))
        if end.name not in came_from or end.name == start.name:  # mirar lo de si start y end son iguales
            raise Error("No path to the end")

        path.append(current_name)
        while current_name != start.name:
            current_name = came_from[current_name]
            path.append(current_name)
        path.reverse()
        print(path)
        return path
