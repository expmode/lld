class PowerSupply:
    def provide_power(self) -> None:
        print("Power Supply: Providing power...")


class CoolingSystem:
    def start_fans(self) -> None:
        print("Cooling System: Fans started...")


class CPU:
    def initialize(self) -> None:
        print("CPU: Initialization started...")


class Memory:
    def self_test(self) -> None:
        print("Memory: Self-test passed...")


class HardDrive:
    def spin_up(self) -> None:
        print("Hard Drive: Spinning up...")


class BIOS:
    def boot(self, cpu: CPU, memory: Memory) -> None:
        print("BIOS: Booting CPU and Memory checks...")
        cpu.initialize()
        memory.self_test()


class OperatingSystem:
    def load(self) -> None:
        print("Operating System: Loading into memory...")


class ComputerFacade:
    def __init__(self):
        self.power_supply = PowerSupply()
        self.cooling_system = CoolingSystem()
        self.cpu = CPU()
        self.memory = Memory()
        self.hard_drive = HardDrive()
        self.bios = BIOS()
        self.os = OperatingSystem()

    def start_computer(self) -> None:
        print("----- Starting Computer -----")
        self.power_supply.provide_power()
        self.cooling_system.start_fans()
        self.bios.boot(self.cpu, self.memory)
        self.hard_drive.spin_up()
        self.os.load()
        print("Computer Booted Successfully!")


def main() -> None:
    computer = ComputerFacade()
    computer.start_computer()


if __name__ == "__main__":
    main()
