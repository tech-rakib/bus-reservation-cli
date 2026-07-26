class Admin:
    def __init__(self):
        self.username = "admin"
        self.password = "1234"

    def login(self, username, password):
        if username == self.username and password == self.password:
            return True
        else:
            return False