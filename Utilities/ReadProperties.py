from configparser import ConfigParser

config = ConfigParser()
config.read("Configuration/config.ini")

class Readconfig:

    @staticmethod
    def get_application_URL():
        baseurl = config.get("common info", "baseURL")
        return baseurl
