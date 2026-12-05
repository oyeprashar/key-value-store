from abc import ABC, abstractmethod

class AuthenticationService(ABC):

    @abstractmethod
    def login(self):
        pass

    @abstractmethod
    def register(self):
        pass

    @abstractmethod
    def isUserLoggedIn(self):
        pass
