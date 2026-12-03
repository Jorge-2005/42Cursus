from zones import Zone


class Drone():
    def __init__(self, drone_id: str, path: list[Zone]) -> None:
        self.drone_id = drone_id
        self.path = path
        self.path_index = 0
        self.has_ended = False

    def get_current_zone(self) -> Zone:
        return self.path[self.path_index]

    def move_drone(self) -> None:

        if self.has_ended:
            return

        if self.path_index < len(self.path) - 1:
            self.path_index += 1
        if self.path_index == len(self.path) - 1:
            self.has_ended = True
