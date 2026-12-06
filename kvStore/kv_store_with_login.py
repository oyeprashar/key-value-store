
from kvStore.kv_store import KVStore


class KVStoreWithLogin(KVStore):

    def __init__(self, authenticationService, encryptionService):
        self.authenticationService = authenticationService
        self.encryptionService = encryptionService
        self.store = {}

    def get(self, credentials, key):

        if not self.authenticationService.login(credentials):
            raise Exception("Unauthorized request")

        if self.store.get(credentials.userID) is None:
            return None

        userStore = self.store[credentials.userID]
        encryptedValue = userStore.get(key)

        if encryptedValue is None:
            return None

        return self.encryptionService.decrypt(credentials.password, encryptedValue)

    def put(self, credentials, key, value):

        if not self.authenticationService.login(credentials):
            raise Exception("Unauthorized request")

        if credentials.userID not in self.store:
            self.store[credentials.userID] = {}

        userStore = self.store[credentials.userID]
        userStore[key] = self.encryptionService.encrypt(credentials.password, value)
        return True

