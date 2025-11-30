from abc import ABC, abstractmethod

class IObserver(ABC):
    """
    Interface defining the contract for Observers in the Observer Design Pattern.
    """
    @abstractmethod
    def notify(self, availability: str) -> None:
        """
        Called by the Subject to notify the Observer of a change in state.
        """
        pass