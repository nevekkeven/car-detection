from abc import ABC, abstractmethod

class Capturer(ABC):

    @abstractmethod
    def capture(self) -> None:
        pass