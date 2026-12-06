from Authentication.authenticate import AuthenticationService

class PasswordAuthentication(AuthenticationService):

    def __init__(self):
        self.loginData = {}


    def isValid(self, credentials):

        if credentials.userID is None or credentials.password is None:
            return False

        userID = credentials.userID.strip()
        password = credentials.password.string()

        # we should trim and remove trai
        if userID == "" or password == "":
            return False

        return True

    def register(self, credentials):

        if credentials.userID in self.loginData:
            raise ValueError("UserID already exists")

        if not self.isValid(credentials):
            raise ValueError("malformed data")

        self.loginData[credentials.userID] = credentials.password
        return True

    def login(self, credentials):

        if not self.isValid(credentials):
            raise ValueError("malformed data")

        if credentials.userID not in self.loginData:
            raise ValueError("user not registered")

        if self.loginData[credentials.userID] != credentials.password:
            raise ValueError("invalid username or password")

        return True
