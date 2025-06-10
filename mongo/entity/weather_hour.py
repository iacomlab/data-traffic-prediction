from mongo_manager import ObjetoMongoAbstract


class WeatherHour(ObjetoMongoAbstract):
    def __init__(self, day: int, month: int, year: int, hour:int, datetime, precip,
                 precipprob, temp: float, feelslike: float, dew: float, humidity: float, windspeed: float,
                 cloudcover: float, conditions: str, icon: str, _id=None, **kwargs):
        super().__init__(_id, **kwargs)
        self.day = day
        self.month = month
        self.year = year
        self.hour = hour
        self.datetime = datetime
        self.precip = precip
        self.precipprob = precipprob
        self.temp = temp
        self.feelslike = feelslike
        self.dew = dew
        self.humidity = humidity
        self.windspeed = windspeed
        self.cloudcover = cloudcover
        self.conditions = conditions
        self.icon = icon

    def __repr__(self):
        return (f'WeatherHour {self.day}/{self.month}/{self.year} {self.hour}'
                f'({self.conditions}): {self.temp}ºC, {self.precip}mm, {self.humidity}%')

    def __str__(self):
        return (f'WeatherHour {self.day}/{self.month}/{self.year} {self.hour}'
                f'({self.conditions}): {self.temp}ºC, {self.precip}mm, {self.humidity}%')

    def return_json_front(self):
        return {
            'date': f'{self.day}/{self.month}/{self.year} {self.hour}h',
            'conditions': self.conditions,
            'temperature': f'{self.temp} ºC',
            'wind chill': f'{self.feelslike} ºC',
            'cloud cover': f'{self.cloudcover}%',
            'rainfall': f'{self.precip} mm',
            'humidity': f'{self.humidity}%',
            'wind speed': f'{self.windspeed} m/s'
        }