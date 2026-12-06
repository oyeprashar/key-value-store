from abc import ABC, abstractmethod

class KVStore(ABC):

    @abstractmethod
    def put(self, sessionToken, key, value):
        pass

    @abstractmethod
    def get(self, sessionToken, key):
        pass
