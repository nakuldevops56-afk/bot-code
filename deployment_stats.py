from telegram import Update, message,InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, ConversationHandler, CallbackContext
from tabulate import tabulate
from base_logger import logger
import os
from pymongo import MongoClient
from itertools import count
from datetime import datetime,timedelta
import time
import base64
import string
import random
import requests
import json
import pandas as pd
from settings import __init__
# Stages for conversation handling.
DEPLOYMENT_DATA = range(1)

def get_mongotime(days=0):
    now = datetime.now() - timedelta(days=days)
    date=now.strftime("%Y-%m-%d")
    dtime=f'{date}'
    return dtime

# Authenticate user access on bot.
def user_auth(update: Update, context: CallbackContext):
    try:
        update.message.reply_text(f"Hi User,\nGreetings !!\n\n\Please enter the number of old days data you want.\n 0 represents today and 1 represents yesterday.")
        return DEPLOYMENT_DATA
    except Exception as e:
        logger.exception(f"Exception: {e}")

def deployment_data(update: Update, context: CallbackContext):
     user_input = update.message.text
     dtime = get_mongotime(int(user_input))
     print(dtime)
     if user_input is not None:
         try:
             uri = "mongodb://mongoadmin:airtel123@10.5.31.144:27017/?authSource=admin&readPreference=primary&appname=MongoDB%20Compass&directConnection=true&ssl=false"
             client = MongoClient(uri)
             db = client.Deployment_data
             coll = db.Deployment_stats_AirtelWork_prod
             deployment_query = [{ "$match":{ "deployment_date" : f'{dtime}'}}]


             deployment_data = coll.aggregate(deployment_query)
             df = pd.DataFrame()
             print(f"1{deployment_data}")
             for record in deployment_data:

                df = df.append(record, ignore_index=True)
                print(f"2{df.columns.values.tolist()}")

                df.sort_values(by=['deployment_time'], inplace=True)
                try:
                    if 'Reason' in df.columns.values.tolist():
                        df.drop(['Reason', 'notification','proceed_deployment'], axis=1, inplace=True)
                except Exception as e:
                    logger.exception(f"Exception: {e}")
                df.reindex()
                df.drop('deployment_date', axis=1, inplace=True)
                df.drop('_id', axis=1, inplace=True)
                df.drop('annotation', axis=1, inplace=True)
                df.drop('build_number', axis=1, inplace=True)
                df.drop('pod_names', axis=1)
                print(f"3{df.columns.values.tolist()}")
                
             output=(tabulate(df, tablefmt="grid"))
             char_limit=4094
             outputsplit = [output[i:i+char_limit] for i in range(0, len(output), char_limit)]
             if output == "":
                 update.message.reply_text(f"No deployment data found.")
             else:
                 for j in range(0,len(outputsplit)):
                     update.message.reply_text(f"{outputsplit[j]}")
             return ConversationHandler.END

         except Exception as e:
            logger.exception(f"Exception: {e}")
            update.message.reply_text(f"No deployment data found exception.")
            return ConversationHandler.END
