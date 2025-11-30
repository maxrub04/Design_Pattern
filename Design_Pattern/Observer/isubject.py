from abc import ABC, abstractmethod
from Design_Pattern.Observer.iobserver import IObserver

class ISubject(ABC):
    """
    Interface defining the contract for the Subject in the Observer Design Pattern.
    The Subject maintains a list of observers and notifies them of state changes.
    """

    @abstractmethod
    def register_observer(self, observer: 'IObserver') -> None:
        """
        Registers an observer to the subject.
        """
        pass

    @abstractmethod
    def remove_observer(self, observer: 'IObserver') -> None:
        """
        Removes an observer from the subject.
        """
        pass

    @abstractmethod
    def notify_observers(self) -> None:
        """
        Notifies all registered observers about a state change.
        """
        pass