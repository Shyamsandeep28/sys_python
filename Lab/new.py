class AppConfig:

    _instance = None

    def __new__(cls):

        if cls._instance is None:
            cls._instance = super().__new__(cls)

        return cls._instance

    def __init__(self):
        self.database = "MySQL"
        self.debug_mode = True


config1 = AppConfig()
config2 = AppConfig()

print("Config 1 database:", config1.database)
print("Config 2 database:", config2.database)

print("Are they the same object?", config1 is config2)

config1.debug_mode = False

print("Config 1 debug mode:", config1.debug_mode)
print("Config 2 debug mode:", config2.debug_mode)