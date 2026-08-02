import os
import json
import subprocess

CONFIG_PATH = "config/config.json"


def config_exists():

    if not os.path.exists(CONFIG_PATH):
        return False

    try:

        with open(CONFIG_PATH, "r") as file:

            data = json.load(file)

        return data != {}

    except:

        return False


def run_setup():

    subprocess.run(["python", "assistant/setup.py"])


def load_config():

    with open(CONFIG_PATH, "r") as file:

        return json.load(file)