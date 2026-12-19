from telegram import Update, message,InlineKeyboardButton, InlineKeyboardMarkup,Message
from telegram.ext import Updater, ConversationHandler, CallbackContext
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
from settings import __init__
import configparser

# Stages for conversation handling.
ALERTS = range(1)


def get_mongotime(days=0):
    now = datetime.now() - timedelta(days=days)
    date=now.strftime("%Y-%m-%d")
    dtime=f'{date}'
    return dtime

# Authenticate user access on bot.
def user_auth(update: Update, context: CallbackContext):
    try:
        update.message.reply_text(f"Hi User,\nGreetings !!\n\n\Please enter the number of old days data you want.\n 0 represents today and 1 represents yesterday.")
        return ALERTS
    except Exception as e:
        logger.exception(f"Exception: {e}")

def read(update: Update, context: CallbackContext):
     red_records = ""
     orange_records = ""
     yellow_records = ""
     count_red = 0
     count_orange = 0
     count_yellow = 0
     user_input = update.message.text
     print(type(user_input))
     dtime = get_mongotime(int(user_input))
     print(dtime)
     if user_input is not None:
         try:
             uri = "mongodb://mongoadmin:airtel123@10.5.31.144:27017/?authSource=admin&readPreference=primary&appname=MongoDB%20Compass&directConnection=true&ssl=false"
             client = MongoClient(uri)
             db = client.alertmanager
             coll = db.alerts
             red_alert_query = [{ "$match":{ "Status" : "firing"}},  { "$match":{ "date" : f'{dtime}'}}, { "$match":{ "Severity" : "red"}},{"$group": {"_id": "$Component", "count": {"$sum": 1}}}]
             orange_alert_query = [{ "$match":{ "Status" : "firing"}},  { "$match":{ "date" : f'{dtime}'}}, { "$match":{ "Severity" : "orange"}},{"$group": {"_id": "$Component", "count": {"$sum": 1}}}]
             yellow_alert_query = [{ "$match":{ "Status" : "firing"}},  { "$match":{ "date" : f'{dtime}'}}, { "$match":{ "Severity" : "yellow"}},{"$group": {"_id": "$Component", "count": {"$sum": 1}}}]

             cursor_red = coll.aggregate(red_alert_query)
             cursor_orange = coll.aggregate(orange_alert_query)
             cursor_yellow = coll.aggregate(yellow_alert_query)

             for record in cursor_red:
                # print(f"Red alert data: {record}")
                red_records += f"{record} \n"
                count_red += record['count']
             update.message.reply_text(f"Red alert data:{dtime}\n {red_records}")
             update.message.reply_text(f"Total Red alert count: {count_red}")
             # print(f"Total Red alert data: {count_red}")

             for record in cursor_orange:
                orange_records += f"{record} \n"
                count_orange += record['count']
             update.message.reply_text(f"Orange alert data:{dtime}\n {orange_records}")
             update.message.reply_text(f"Total Orange alert count: {count_orange}")

             for record in cursor_yellow:
                yellow_records += f"{record} \n"
                count_yellow += record['count']
             update.message.reply_text(f"Yellow alert data:{dtime}\n {yellow_records}")
             update.message.reply_text(f"Total Yellow alert count: {count_yellow}")
             return ConversationHandler.END

         except Exception as e:
            logger.exception(f"Exception: {e}")
            update.message.reply_text(f"Error while fetching alerts data")
            return ConversationHandler.END

def open_alerts(update: Update, context: CallbackContext):
    unique_alerts = {}
    try:
        mongo_client = MongoClient('mongodb://mongoadmin:airtel123@10.5.31.144:27017/admin')
        db = mongo_client['alertmanager']
        collection = db['alerts']
        
        # Get the start and end time for today
        today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        Start_date = today - timedelta(days=2)
        End_date = today + timedelta(days=1)
        
        # Create the query to fetch entries for today
        query = {
            'Status': 'firing',
            'datetime': {
                '$gte': Start_date,
                '$lt': End_date
            }
        }
        # Find all entries with firing status
        firing_entries = collection.find(query)
        unique_alerts = {}
        # Iterate over the firing entries
        for entry in firing_entries:
            
            # Get field values from the firing entry
            AlertName = entry['AlertName']
            Status = entry['Status']
            Component = entry['Component']
            Service = entry['Service']
            Phase = entry['Phase']
            Severity = entry['Severity']
            date = entry['date']
            Issue_Start_Time = entry['Issue_Start_Time']
            Dashboard = entry['Dashboard']

            # Check if there are any other entries with resolved status that match the field values
            resolved_entry = collection.find_one({
                "Status": "resolved",
                "AlertName": AlertName,
                "Component": Component,
                "Severity": Severity,
                "Issue_Start_Time": Issue_Start_Time,
                "Phase": Phase,
                "Service": Service
            })
            if not resolved_entry:
                if AlertName not in unique_alerts.keys():
                    unique_alerts[AlertName] = Issue_Start_Time
                    update.message.reply_text(f"Alert Name: {AlertName}\nSeverity: {Severity}\nservice: {Service}\nOwner: \nAlert Start Time: {Issue_Start_Time}\nComponent: {Component}\nDashboard: {Dashboard}")

        update.message.reply_text(f"Total Open alerts: {len(unique_alerts)}")
        return ConversationHandler.END
    except Exception as e:
        logger.exception(f"Exception: {e}")
        update.message.reply_text(f"Error while getting open alerts data.")
        return ConversationHandler.END
