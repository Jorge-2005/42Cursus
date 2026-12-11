import sys
from error import Error
from map import Map
from parser import parse_map
from pathfinder import PathFinder
from simulation import Simulation


def main() -> None:
    try:
        if len(sys.argv) != 2:
            raise Error("You need only 1 argument")
        map: Map = parse_map(sys.argv[1])
        path_finder: PathFinder = PathFinder(map.graph)
        sim: Simulation = Simulation(map, path_finder.shortest_path())
        # print(map.nb_drones)
        # print(map.graph.zones.keys())
        # path_finder.shortest_path()
        sim.run()
    except Error as e:
        print(e)
        sys.exit(1)


if __name__ == "__main__":
    main()
