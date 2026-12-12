from drone import Drone
from map import Map
from zones import Zone, ZoneTypes, Connection
from error import Error


class Simulation():
    """Run the turn-by-turn movement of all the drones."""

    def __init__(self, map_info: Map, paths: list[list[Zone]]) -> None:
        """Create the drones and the counters used in every turn."""

        self.graph = map_info.graph
        self.drones: list[Drone] = [
            Drone(f"D{i}", path) for i, path in enumerate(paths, start=1)]
        self.occupancy: dict[str, int] = {
            name: 0 for name in self.graph.zones}
        self.link_usage: dict[Connection, int] = {}
        self.turns = 0

    def can_move(self, drone: Drone) -> bool:
        """Check if the drone has room in the next zone and in the link."""

        current: Zone = drone.get_current_zone()
        next_zone: Zone = drone.get_next_zone()
        connection: Connection = self.graph.get_connection(
            current.name, next_zone.name)

        if not next_zone.end_hub:
            busy: int = (self.occupancy[next_zone.name]
                         - self.leaving_soon(next_zone))
            if busy >= next_zone.max_drones:
                return False

        if self.link_usage.get(connection, 0) >= connection.max_link_capacity:
            return False

        return True

    def execute_move(self, drone: Drone) -> str:
        """Move the drone one step and return its movement for the output."""

        current: Zone = drone.get_current_zone()
        next_zone: Zone = drone.get_next_zone()
        connection: Connection = self.graph.get_connection(
            current.name, next_zone.name)

        if not current.start_hub:
            self.occupancy[current.name] -= 1
        if not next_zone.end_hub:
            self.occupancy[next_zone.name] += 1
        self.link_usage[connection] = self.link_usage.get(connection, 0) + 1

        if next_zone.zone_type == ZoneTypes.RESTRICTED:
            drone.in_flight = True
            return f"{drone.drone_id}-{current.name}-{next_zone.name}"

        drone.move_drone()
        return f"{drone.drone_id}-{next_zone.name}"

    def land_drone(self, drone: Drone) -> str:
        """Finish the flight of a drone and return its output movement."""

        next_zone: Zone = drone.get_next_zone()

        drone.in_flight = False
        drone.move_drone()
        return f"{drone.drone_id}-{next_zone.name}"

    def move_turn(self) -> list[str]:
        """Play one turn and return the movements done in it."""

        self.link_usage = {}
        movements: list[str] = []

        flying: list[Drone] = [d for d in self.drones if d.in_flight]
        others: list[Drone] = [
            d for d in self.drones if not d.in_flight and not d.has_ended]
        others.sort(key=lambda d: d.path_index, reverse=True)

        for drone in flying:
            movements.append(self.land_drone(drone))

        for drone in others:
            if self.can_move(drone):
                movements.append(self.execute_move(drone))

        return movements

    def run(self) -> None:
        """Play turns until every drone has reached the end zone."""

        while not all(drone.has_ended for drone in self.drones):
            movements: list[str] = self.move_turn()
            if not movements:
                raise Error("The drones are stuck, no movement is possible")
            print(" ".join(movements))
            self.turns += 1

    def leaving_soon(self, zone: Zone) -> int:
        """Count the drones inside a restricted zone that will leave it
        next turn because their next zone is the end."""

        if zone.zone_type != ZoneTypes.RESTRICTED:
            return 0

        count: int = 0
        for d in self.drones:
            if (not d.has_ended and not d.in_flight
                    and d.get_current_zone() == zone
                    and d.get_next_zone().end_hub):
                count += 1
        if count == 0:
            return 0

        link: Connection = self.graph.get_connection(
            zone.name, self.graph.get_end().name)
        return min(count, link.max_link_capacity)
