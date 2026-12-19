import time
from telegram import *
from telegram.ext import *
import requests
import re
import os
import json
from base_logger import logger
from settings import __init__
from arw_bot import utils

     
def auto_repush(context: CallbackContext):
    try:
        api_call = "http://10.241.99.194:9090/api/v1/alerts"
        response = requests.get(api_call)
        body = json.loads(response.text)
        parsed_message = body['data']['alerts']
        for alert in parsed_message:
            state = alert['state']
            if state == "pending":
                alertname = alert['labels']['alertname']
                print(f"alertname: {alertname}")
                if alertname == "Dth Pendency By Prophet":
                  last_build_number = requests.get("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/airtelwork-all-in-one-lob-automation/lastBuild/buildNumber")
                  last_build_number = last_build_number.text
                  build = requests.post("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/airtelwork-all-in-one-lob-automation/buildWithParameters?postgres_slave_ip=10.241.128.194&postgres_slave_port=5431&quarter=2023.q1&dth_order_handling=True")
                  time.sleep(10)
                  current_build_number = requests.get("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/airtelwork-all-in-one-lob-automation/lastBuild/buildNumber")
                  current_build_number = current_build_number.text
                  if current_build_number > last_build_number:
                     URL= "http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/airtelwork-all-in-one-lob-automation/%s/console"%(current_build_number)
                     telegram_group_id=os.environ.get("AlertManager_group_id")
                     utils.send_notification(f'DTH self heal repush is done because of high pendency\n{URL}',telegram_group_id)
                     #requests.post(SEND_URL, json={'chat_id': '-733383769' , 'text': f'Auto repush has been done\n{URL}'})
    except Exception as e:
        logger.exception(f"Exception: {e}")
        




