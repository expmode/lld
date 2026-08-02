from abc import ABC, abstractmethod


class Command(ABC):
    @abstractmethod
    def execute(self) -> None:
        pass

    @abstractmethod
    def undo(self) -> None:
        pass


class Light:
    def on(self) -> None:
        print("Light is ON")

    def off(self) -> None:
        print("Light is OFF")


class Fan:
    def on(self) -> None:
        print("Fan is ON")

    def off(self) -> None:
        print("Fan is OFF")


class LightCommand(Command):
    def __init__(self, light: Light):
        self.light = light

    def execute(self) -> None:
        self.light.on()

    def undo(self) -> None:
        self.light.off()


class FanCommand(Command):
    def __init__(self, fan: Fan):
        self.fan = fan

    def execute(self) -> None:
        self.fan.on()

    def undo(self) -> None:
        self.fan.off()


class RemoteController:
    NUM_BUTTONS = 4

    def __init__(self):
        self.buttons: list[Command | None] = [None] * self.NUM_BUTTONS
        self.button_pressed: list[bool] = [False] * self.NUM_BUTTONS

    def set_command(self, idx: int, cmd: Command) -> None:
        if 0 <= idx < self.NUM_BUTTONS:
            self.buttons[idx] = cmd
            self.button_pressed[idx] = False

    def press_button(self, idx: int) -> None:
        if 0 <= idx < self.NUM_BUTTONS and self.buttons[idx] is not None:
            if not self.button_pressed[idx]:
                self.buttons[idx].execute()
            else:
                self.buttons[idx].undo()
            self.button_pressed[idx] = not self.button_pressed[idx]
        else:
            print(f"No command assigned at button {idx}")


def main() -> None:
    living_room_light = Light()
    ceiling_fan = Fan()

    remote = RemoteController()

    remote.set_command(0, LightCommand(living_room_light))
    remote.set_command(1, FanCommand(ceiling_fan))

    print("--- Toggling Light Button 0 ---")
    remote.press_button(0)
    remote.press_button(0)

    print("--- Toggling Fan Button 1 ---")
    remote.press_button(1)
    remote.press_button(1)

    print("--- Pressing Unassigned Button 2 ---")
    remote.press_button(2)


if __name__ == "__main__":
    main()
