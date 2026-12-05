from kv_store import KVStore


class KVStoreWithLogin(KVStore):

    def login(self):
        pass

    def isAuthorized(self):
        pass

    def get(self, key):

        if not self.isAuthorized():
            raise Exception("Unauthorized")



        pass

    def put(self, key, value):

        if not self.isAuthorized():
            raise Exception("Unauthorized")
        pass
