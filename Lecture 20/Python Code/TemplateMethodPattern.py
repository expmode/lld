from abc import ABC, abstractmethod


class ModelTrainer(ABC):
    def train_pipeline(self, data_path: str) -> None:
        self.load_data(data_path)
        self.preprocess_data()
        self.train_model()
        self.evaluate_model()
        self.save_model()

    def load_data(self, path: str) -> None:
        print(f"[Common] Loading dataset from {path}")

    def preprocess_data(self) -> None:
        print("[Common] Splitting into train/test and normalizing")

    @abstractmethod
    def train_model(self) -> None:
        pass

    @abstractmethod
    def evaluate_model(self) -> None:
        pass

    def save_model(self) -> None:
        print("[Common] Saving model to disk as default format")


class NeuralNetworkTrainer(ModelTrainer):
    def train_model(self) -> None:
        print("[NeuralNet] Training Neural Network for 100 epochs")

    def evaluate_model(self) -> None:
        print("[NeuralNet] Evaluating accuracy and loss on validation set")

    def save_model(self) -> None:
        print("[NeuralNet] Serializing network weights to .h5 file")


class DecisionTreeTrainer(ModelTrainer):
    def train_model(self) -> None:
        print("[DecisionTree] Building decision tree with max_depth=5")

    def evaluate_model(self) -> None:
        print(
            "[DecisionTree] Computing classification report (precision/recall)"
        )


def main() -> None:
    print("=== Neural Network Training ===")
    nn_trainer: ModelTrainer = NeuralNetworkTrainer()
    nn_trainer.train_pipeline("data/images/")

    print("\n=== Decision Tree Training ===")
    dt_trainer: ModelTrainer = DecisionTreeTrainer()
    dt_trainer.train_pipeline("data/iris.csv")


if __name__ == "__main__":
    main()
