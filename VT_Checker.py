import requests
import json
from dotenv import load_dotenv
import os
load_dotenv()
apikey = os.getenv('API-KEY')


info_search = "a15913d36caf61602fda123920c150481054e6d1f049e9a27f4d268d8f3cc02d"


def request_hash(info_search):
    #realiza a request para VT buscar por uma hash

    url = f"https://www.virustotal.com/api/v3/files/{info_search}"

    headers = {
        "x-apikey": f"{apikey}",
        "accept": "application/json"
    }

    response = requests.get(url, headers=headers)
    with open(f'virustotal/search_{info_search}.json', 'w') as f:
        f.write(response.text)


def list_score(info_search):
    #listar o score apresentado pelos vendors

    with open(f'virustotal/search_{info_search}.json', 'r') as jData:
        data = json.load(jData)
    dict_vendors = data["data"]["attributes"]["last_analysis_results"]

    for x in dict_vendors:
        print(" ---------------------------------------------------------")
        print(x)
        print("Method: " + str(dict_vendors[x]["method"]))
        print("Engine Name: " + str(dict_vendors[x]["engine_name"]))
        print("Engine Version: " + str(dict_vendors[x]["engine_version"]))
        print("Engine Update: " + str(dict_vendors[x]["engine_update"]))
        print("Category: " + str(dict_vendors[x]["category"]))
        print("Result: " + str(dict_vendors[x]["result"]))

request_hash(info_search)
print(list_score(info_search))