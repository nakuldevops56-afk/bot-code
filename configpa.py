import configparser
import os
from settings import __init__


class configpa:
    configdata = configparser.ConfigParser()
    configdata.read(os.environ.get("config_cfg"))
    chat_id = configdata['key']['chat_id']
    token = configdata['key']['token']

a = configpa()
