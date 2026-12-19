from telegram import Update, message,InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, ConversationHandler, CallbackContext
import configparser
import os
from pymongo import MongoClient
from itertools import count
import datetime 
#from urllib.parse import quote_plus
#import pytz
from datetime import timedelta
import time
import base64
import string
import random

def test(update: Update, context=CallbackContext):
  global user_input,username
  key = ""
  user_group_type = update.message.chat.type
  if user_group_type != "group": 
    user_input = update.message.text
    userid = update.message.from_user.username
    username = update.message.from_user.first_name
    #uri = "mongodb://mongoadmin:airtel123@10.5.31.144:27017/?authSource=admin&readPreference=primary&appname=MongoDB%20Compass&directConnection=true&ssl=false"
    uri = os.environ.get("mongo_uri")
    client = MongoClient(uri)
    db = client.selfheal_user_auth_keys
    coll = db.user_key
    cursor = coll.find({})
    for doc in cursor:
      existuser=doc['User Id']
      print(existuser)
      if userid == existuser:
        key=doc['key']
        update.message.reply_text(f"hi {username} you have already a key\n{key}")
    if key == "":  
     x = ''.join(random.choice(string.ascii_uppercase + string.ascii_lowercase + string.digits) for _ in range(16))
     key=base64.b32encode(bytearray(x, 'ascii')).decode('utf-8')
     current_date = datetime.datetime.now()
     bot_record = {"User Name":username,"User Id":userid,"key":key,"createdAt":current_date,"date": datetime.datetime.utcnow()}
     # Insert Data
     record_id = coll.insert_one(bot_record)
     cursor = coll.find({})
     for record in cursor:
       print(f'{record}')
     update.message.reply_text(f"hi {username} your key has been generated\n{key}")

def mongo_write(username,key,userid):
     uri = "mongodb://mongoadmin:airtel123@10.5.31.144:27017/?authSource=admin&readPreference=primary&appname=MongoDB%20Compass&directConnection=true&ssl=false"
     client = MongoClient(uri)
     db = client.selfheal_user_auth_keys
     coll = db.user_key
     current_date = datetime.datetime.now()
     bot_record = {"User Name":username,"User Id":userid,"key":key,"createdAt":current_date,"date": datetime.datetime.utcnow()}
     # Insert Data
     record_id = coll.insert_one(bot_record)
     cursor = coll.find({})
     for record in cursor:
       print(f'{record}')
  
def mongo_read():
     uri = "mongodb://mongoadmin:airtel123@10.5.31.144:27017/?authSource=admin&readPreference=primary&appname=MongoDB%20Compass&directConnection=true&ssl=false"
     client = MongoClient(uri)
     db = client.selfheal_user_auth_keys
     coll = db.user_key
     cursor = coll.find({})
     return cursor
