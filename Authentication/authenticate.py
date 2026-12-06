from abc import ABC, abstractmethod

class AuthenticationService(ABC):

    @abstractmethod
    def login(self, credentials):
        pass

    @abstractmethod
    def register(self, credentials):
        pass

    @abstractmethod
    def isUserLoggedIn(self, credentials):
        pass
