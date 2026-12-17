from typing import Any
import requests as httpclient
import os
from dotenv import load_dotenv
import json
import re
import rich

from pathlib import Path
print(type("os"))
# Defining pathobjects:
THANATOS_OSS_DIR = Path(__file__).resolve().parent
PROJECT_DIR = THANATOS_OSS_DIR.parent
TOKEN_FILE = PROJECT_DIR / "Important_files" / "token.txt"
TABLES_DIR = PROJECT_DIR / "Tables"

# stuff
load_dotenv()
CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")

class JsonMethods:
    @staticmethod
    def write_json(dict, json_file="test.json"):
        json_str = json.dumps(dict, indent=4)
        with open(json_file, "w") as f:
            f.write(json_str)

    @staticmethod
    def read_json(json_file="test.json") -> dict[Any, Any]:
        json_str = ""
        with open(json_file, "r") as f:
            for line in f:
                json_str = json_str + line
        data = json.loads(json_str)
        return data

class OsuAPIToken:
    @staticmethod
    def get_token() -> str:
        try:
            token = OsuAPIToken.TokenFile.read_token()
        except FileNotFoundError:
            print("Requesting new token")
            response = httpclient.post(
                url="https://osu.ppy.sh/oauth/token",
                headers={
                    "Accept": "application/json",
                    "Content-Type": "application/json",
                },
                json={
                    "client_id": CLIENT_ID,
                    "client_secret": CLIENT_SECRET,
                    "scope": "public",
                    "grant_type": "client_credentials",
                },
            ).json()
            token = response["access_token"]
            OsuAPIToken.TokenFile.write_token(token)
        return token

    class TokenFile:
        @staticmethod
        def write_token(token: str, file=TOKEN_FILE):
            with open(file, "w", encoding="utf-8") as f:
                f.write(token)

        @staticmethod
        def read_token(file=TOKEN_FILE) -> str:
            with open(file, "r", encoding="utf-8") as f:
                return f.read()

class OsuUsers:  # basically useless class
    @staticmethod
    def get_users(user_ids):  # töötab, aga pole mõtet kasutada
        token = OsuAPIToken.get_token()
        url = "https://osu.ppy.sh/api/v2/users"
        params = {"ids[]": user_ids}
        headersToken = {
            "Accept": "application/json",
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
        }
        response_dict = httpclient.get(url, headers=headersToken, params=params).json()

        json_file = "Users_" + str(user_ids) + ".json"
        json_str = json.dumps(response_dict, indent=4)
        with open(json_file, "w") as f:
            f.write(json_str)
        return response_dict
