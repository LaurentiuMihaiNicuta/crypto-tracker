import requests

class CryptoApi:
    API_KEY = "USE YOUR OWN DATA HERE"
    URL = "https://api.freecryptoapi.com/v1/getData"

    def __init__(self,*symbols):
       self.data = []
       for symbol in symbols:
           # print("I ENTERED THE API LOOP")
           headers = {"Authorization": f"Bearer {self.API_KEY}"}
           params = {"symbol": symbol}
           response = requests.get(self.URL,params = params, headers = headers)
           response.raise_for_status()
           self.data.append(response.json())



    def get_data(self):
        return self.data


crypto = CryptoApi("BTC","ETH")
print(crypto.get_data())

