from zones import Zone, Connection, ZoneTypes
from error import Error


class Graph():
    """Represent a graph containing zones and their connections."""

    def __init__(self) -> None:
        """Initialize an empty graph."""

        self.zones: dict[str, Zone] = {}
        self.connections: dict[str, list[Connection]] = {}
        self.start: Zone | None = None
        self.end: Zone | None = None

    def add_zone(self, new_zone: Zone) -> None:
        """Add a new zone to the graph."""

        if new_zone.name in self.zones:
            raise Error(f"The zone '{new_zone.name}' already exist")

        self.zones[new_zone.name] = new_zone
        self.connections[new_zone.name] = []

        if new_zone.start_hub:
            self.start = new_zone
        if new_zone.end_hub:
            self.end = new_zone

    def get_start(self) -> Zone:
        """Get the starting zone of the graph."""

        if self.start is None:
            raise Error("The graph has no start zone")
        return self.start

    def get_end(self) -> Zone:
        """Get the ending zone of the graph."""

        if self.end is None:
            raise Error("The graph has no end zone")
        return self.end

    def get_zone(self, g_zone: str) -> Zone:
        """Get a zone by its name."""

        if g_zone in self.zones:
            return self.zones[g_zone]
        else:
            raise Error(f"Zone {g_zone} not found")

    def add_connection(self, new_connect: Connection) -> None:
        """Add a bidirectional connection between two zones."""

        if (new_connect.zone1.name not in self.zones or
                new_connect.zone2.name not in self.zones):
            raise Error("The zones doesn't exist")

        if new_connect.zone1.name == new_connect.zone2.name:
            raise Error("A zone can't connect to itself")

        for i in self.connections[new_connect.zone1.name]:
            if ({new_connect.zone1.name, new_connect.zone2.name} ==
                    {i.zone2.name, i.zone1.name}):
                raise Error("the connection already exist")

        self.connections[new_connect.zone1.name].append(new_connect)
        self.connections[new_connect.zone2.name].append(new_connect)

    def get_connection(self, connect1: str, connect2: str) -> Connection:
        """Get the connection between two zones."""

        if (connect1 not in self.connections or
                connect2 not in self.connections):
            raise Error("The zone doesn't exist")

        for i in self.connections[connect1]:
            if ({connect1, connect2} == {i.zone2.name, i.zone1.name}):
                return i
        raise Error("The conexion doesn't exist")

    def get_neighbors(self, zone: str) -> list[Zone]:
        """Get all zones directly connected to the specified zone except
        if the ZoneType is BLOCKED."""  # cambiarlo por 1 linea

        if zone not in self.connections:
            raise Error(f"Zone '{zone}' not found")
        neigh: list[Zone] = []
        for i in self.connections[zone]:
            if i.zone1.name == zone:
                if (i.zone2.zone_type == ZoneTypes.BLOCKED):
                    continue
                neigh.append(i.zone2)
            else:
                if (i.zone1.zone_type == ZoneTypes.BLOCKED):
                    continue
                neigh.append(i.zone1)

        return neigh
