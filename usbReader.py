import json
import os

os.system("lsblk -o name,mountpoint,rm -lpn -J > tmp_usblist.json")

with open(f'tmp_usblist.json', 'r') as jData:
        data = json.load(jData)


for key, val in data.items():
    for i in val:
        if i["rm"] != False:
            if i["mountpoint"] != None:
                print("MOUNTPOINT DETECTADO: " + i["mountpoint"])
            else:
                print("MOUNTPOINT N DETECTADO: " + i["name"])