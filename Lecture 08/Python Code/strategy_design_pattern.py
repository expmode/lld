from abc import ABC, abstractmethod


class WalkableRobot(ABC):
    @abstractmethod
    def walk(self) -> None:
        pass


class NormalWalk(WalkableRobot):
    def walk(self) -> None:
        print("Walking normally...")


class NoWalk(WalkableRobot):
    def walk(self) -> None:
        print("Cannot walk.")


class TalkableRobot(ABC):
    @abstractmethod
    def talk(self) -> None:
        pass


class NormalTalk(TalkableRobot):
    def talk(self) -> None:
        print("Talking normally...")


class NoTalk(TalkableRobot):
    def talk(self) -> None:
        print("Cannot talk.")


class FlyableRobot(ABC):
    @abstractmethod
    def fly(self) -> None:
        pass


class NormalFly(FlyableRobot):
    def fly(self) -> None:
        print("Flying normally...")


class NoFly(FlyableRobot):
    def fly(self) -> None:
        print("Cannot fly.")


class Robot(ABC):
    def __init__(
        self,
        w: WalkableRobot,
        t: TalkableRobot,
        f: FlyableRobot,
    ) -> None:
        self.walk_behavior = w
        self.talk_behavior = t
        self.fly_behavior = f

    def walk(self) -> None:
        self.walk_behavior.walk()

    def talk(self) -> None:
        self.talk_behavior.talk()

    def fly(self) -> None:
        self.fly_behavior.fly()

    @abstractmethod
    def projection(self) -> None:
        pass


class CompanionRobot(Robot):
    def projection(self) -> None:
        print("Displaying friendly companion features...")


class WorkerRobot(Robot):
    def projection(self) -> None:
        print("Displaying worker efficiency stats...")


if __name__ == "__main__":
    robot1: Robot = CompanionRobot(NormalWalk(), NormalTalk(), NoFly())
    robot1.walk()
    robot1.talk()
    robot1.fly()
    robot1.projection()

    print("--------------------")

    robot2: Robot = WorkerRobot(NoWalk(), NoTalk(), NormalFly())
    robot2.walk()
    robot2.talk()
    robot2.fly()
    robot2.projection()
