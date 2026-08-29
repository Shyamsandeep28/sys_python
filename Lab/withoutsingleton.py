# class Appconfig:
#     def __init__(self):
#        self.database="MySQL"
#        self.debug_mode= True

# config1=Appconfig()
# config2=Appconfig()
# print(config1 is config2)


# signgleton pattern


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



print(config1 is config2)
print ("config 1 database", config1.database)
print ("config 2 database", config2.database)


config1.database="Postgre"

print ("config 1 database", config1.database)
print ("config 2 database", config2.database)