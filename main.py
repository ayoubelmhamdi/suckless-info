#!/usr/bin/env python3

import json
import requests
from bs4 import BeautifulSoup

URL = "https://st.suckless.org/patches/"

r = requests.get(URL)
soup = BeautifulSoup(r.text, "html.parser")

with open("const_patches.json", "r") as f:
    old_patches = json.load(f)

for a in soup.select('#nav ul ul a'):
    # name = a.get("href").rstrip("/").split("/")[-1]
    name = a["href"].split("/patches/")[1].strip("/")

    if name:
        if name not in old_patches or old_patches[name].get("status") == "wanted":
            print(name)
