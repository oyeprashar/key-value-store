from abc import ABC, abstractmethod

class KVStore(ABC):

    @abstractmethod
    def put(self, key, value):
        pass

    @abstractmethod
    def get(self, key):
        pass
