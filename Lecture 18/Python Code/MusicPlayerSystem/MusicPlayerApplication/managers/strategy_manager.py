from enums.play_strategy_type import PlayStrategyType
from strategies.custom_queue_strategy import CustomQueueStrategy
from strategies.play_strategy import PlayStrategy
from strategies.random_play_strategy import RandomPlayStrategy
from strategies.sequential_play_strategy import SequentialPlayStrategy


class StrategyManager:
    _instance = None

    def __init__(self):
        self.sequential_strategy = SequentialPlayStrategy()
        self.random_strategy = RandomPlayStrategy()
        self.custom_queue_strategy = CustomQueueStrategy()

    @classmethod
    def get_instance(cls) -> "StrategyManager":
        if cls._instance is None:
            cls._instance = StrategyManager()
        return cls._instance

    def get_strategy(self, strategy_type: PlayStrategyType) -> PlayStrategy:
        if strategy_type == PlayStrategyType.SEQUENTIAL:
            return self.sequential_strategy
        if strategy_type == PlayStrategyType.RANDOM:
            return self.random_strategy
        return self.custom_queue_strategy
