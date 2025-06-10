import os

from mongo_manager import RepositoryBase, ObjetoMongoAbstract

from mongo.entity.weather_hour import WeatherHour


class RepositoryWeatherHour(RepositoryBase[WeatherHour]):
    def __init__(self, connection_collection=None):
        super().__init__(os.getenv('COLLECTION_WEATHER_HOUR'), WeatherHour, connection_collection=connection_collection)

    def find_weather_hour(self, year: int, month: int, day: int, hour: int) -> WeatherHour:
        return self.find_one({'year': year, 'month': month, 'day': day, 'hour': hour})

class RepositoryWeatherHour2(RepositoryBase[ObjetoMongoAbstract]):
    def __init__(self, connection_collection=None):
        super().__init__(os.getenv('COLLECTION_WEATHER_HOUR'), ObjetoMongoAbstract, connection_collection=connection_collection)

    # def find_weather_hour(self, year: int, month: int, day: int, hour: int) -> WeatherHour:
    #     return self.find_one({'year': year, 'month': month, 'day': day, 'hour': hour})
