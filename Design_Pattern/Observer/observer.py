from Design_Pattern.Observer.isubject import ISubject
from Design_Pattern.Observer.iobserver import IObserver


class ConcreteObserver(IObserver):
    """
    Concrete implementation of the Observer.
    Represents a specific user (e.g., a customer) waiting for a notification.
    """

    def __init__(self, user_name: str):
        """
        1. Creating the Observer:
        Initializes the observer with a specific user name.
        Equivalent to the C# Primary Constructor.
        """
        self.user_name = user_name

    def register(self, subject: 'ISubject') -> None:
        """
        Registering the Observer with the Subject:
        """
        subject.register_observer(self)
        print(f"{self.user_name} has been registered.")

    def remove(self, subject: 'ISubject') -> None:
        """
        Removing the Observer from the Subject:
        """
        subject.remove_observer(self)
        print(f"{self.user_name} has been removed.")

    def notify(self, availability: str) -> None:
        """
        Observer will get a notification from the Subject:
        """
        print(f"Hello {self.user_name}, Product is now {availability}")