
# dummy_data = 'BTC,ETH,DOGE'

from crypto_api import CryptoApi


class DataManager:

    def __init__(self,data_list):
        self.data_list = data_list
        self.unpacked_data =[]
        self.coins = []
        self.unpack_data()

    def unpack_data(self):
         self.unpacked_data = self.data_list.split(",")
         # print(self.unpacked_data)

    def get_coins(self):
        crypto = CryptoApi(*self.unpacked_data)
        self.coins = [{
            "symbol": x["symbols"][0]["symbol"],
            "lowest": x["symbols"][0]["lowest"],
            "highest": x["symbols"][0]["highest"],
            "last": x["symbols"][0]["last"],
            "bitcoin": x["symbols"][0]["last_btc"],
            "change": x["symbols"][0]["daily_change_percentage"]
} for x in crypto.get_data()]
        return self.coins

