import sys
from error import Error
from map import Map
from parser import parse_map
from pathfinder import PathFinder
from simulation import Simulation
from zones import Zone


def main() -> None:
    try:
        if len(sys.argv) != 2:
            raise Error("You need only 1 argument")
        map: Map = parse_map(sys.argv[1])
        path_finder: PathFinder = PathFinder(map.graph)
        map_info: Map = parse_map(sys.argv[1])
        path_finder: PathFinder = PathFinder(map_info.graph)
        paths: list[list[Zone]] = path_finder.find_paths(map_info.nb_drones)
        assigned: list[list[Zone]] = path_finder.assign_paths(
            paths, map_info.nb_drones)
        simulation: Simulation = Simulation(map_info, assigned)
        simulation.run()

    except Error as e:
        print(e)
        sys.exit(1)


if __name__ == "__main__":
    main()
