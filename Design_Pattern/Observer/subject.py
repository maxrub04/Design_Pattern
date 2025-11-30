from typing import List

from Design_Pattern.Observer.iobserver import IObserver
from Design_Pattern.Observer.isubject import ISubject


class Subject(ISubject):
    """
    The ConcreteSubject class.
    It holds the state (product info) and notifies observers when the state changes.
    """

    def __init__(self, product_name: str, product_price: int, availability: str):
        """
        Initializes the Subject with product details.
        """
        self._observers: List[IObserver] = []

        self.product_name = product_name
        self.product_price = product_price
        self._availability = availability

    def get_availability(self) -> str:
        """Returns the current availability status."""
        return self._availability

    def set_availability(self, availability: str) -> None:
        """
        Updates the availability and triggers the notification process.
        """
        self._availability = availability
        print("Availability changed from Out of Stock to Available.")
        self.notify_observers()

    def register_observer(self, observer: 'IObserver') -> None:
        """
        Adds an observer to the list.
        """
        if hasattr(observer, 'user_name'):
            print(f"Observer Added : {observer.user_name}")

        self._observers.append(observer)

    def remove_observer(self, observer: 'IObserver') -> None:
        """
        Removes an observer from the list.
        """
        if hasattr(observer, 'user_name'):
            print(f"Observer Removed : {observer.user_name}")

        if observer in self._observers:
            self._observers.remove(observer)

    def notify_observers(self) -> None:
        """
        Iterates over the observers and updates them.
        """
        print(f"Product Name : {self.product_name}, Product Price : {self.product_price} "
              f"is Now available. So, notifying all Registered users.")
        print()

        for observer in self._observers:
            observer.notify(self._availability)