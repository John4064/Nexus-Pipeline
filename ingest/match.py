# Ingest matches
import requests
import json


class MySession(requests.Session):
    def __init__(self, api_key, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.headers.update({"X-Riot-Token": f"{api_key}"})
        self.headers.update({"Content-Type": "application/json"})
        self.headers.update({"Accept": "application/json"})

class RiotClient():
    session= MySession(api_key='RGAPI-d8fc3712-cf14-4f07-bc83-778f8f70a293')

    def __init__(self):
        pass

    def getPuuid(self,name,tag):
        url =f"https://americas.api.riotgames.com/riot/account/v1/accounts/by-riot-id/{name}/{tag}"
        try:
            response = self.session.get(url)
            return response.json()
        except(e):
            print("ERR: {}",e)
            return {}
        
    def getSummonerDataByPuuid(self, puuid):
        url =f"https://americas.api.riotgames.com/lol/summoner/v4/summoners/by-puuid/{puuid}"

        try:
            response = self.session.get(url)
            return response.json()
        except(e):
            print("ERR: {}",e)
            return {}


if __name__ == "__main__":
    #RGAPI-91b97fc5-1d2f-4e93-8908-c7901c2e4d1b

    riotClient= RiotClient()

    #Z3KSvI3pyclq9D7hx8Yrp1jRSV6cGmVn4sIzLo-n7-jVRXHwMftmW6GayNx6YbcpFWX8czj5Gt0WUw
    # print(riotClient.getPuuid("Tidal","RCS"))

    print(riotClient.getSummonerDataByPuuid("Hs0Wp_tTEF0yJbFZ7UX_dReNgWGUJd0OHU0cxdHPFdj6UkjSwhAjKprlPtq0mqbJC6KbZ3-kh4zbCA"))

    



