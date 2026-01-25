import requests
try:
    from functions import constants
except:
    import constants

class weather_man():
    def __init__(self, api_key, city):
        self.url = constants.WEATHER_API
        self.api_key = api_key
        self.city = city
        return(None)
    
    # Make the request
    def get_weather(self):
        params = {
            "q": self.city,
            "key": self.api_key
        }
        r = requests.get(self.url, params=params)
        if (r.status_code == 200):
            to_return = r.json()
        else:
            to_return = {"current": "weather was not found"}
            print(r.status_code)
            print(r.text)
        return(to_return)