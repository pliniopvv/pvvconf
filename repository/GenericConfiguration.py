import os

class GenericConfiguration():
    def __init__(self):
        self.pwd = os.getcwd()
        ...

    def preinstall(self):
        ...

    def install(self):
        ...

    def postinstall(self):
        ...

    def uninstall(self):
        ...