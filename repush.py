from telegram import Update, message
from telegram.ext.callbackcontext import CallbackContext
from telegram.ext import Updater, ConversationHandler, CallbackContext
#from telegram.ext import Updater, ConversationHandler, CallbackContext
from telegram import *
from telegram.ext import *
from arw_bot import utils
import time
import requests
import psycopg2
import re
from base_logger import logger
import os
from settings import __init__
PARAMETERS,BOOLENPARAM=range(2)


myList = ['Rohit9011', 'Nakul3620', 'SachinA1p7', 'Saurabh_thakur100', 'surajairtel', 'Rajesh_saini9', 'amit002_pec', 'anurag8909', 'siddh0111', 'Anujmavi03', 'vipin9458', 'pdcdev', 'Karishmasingh12']


def pendency_repush(update: Update, context=CallbackContext):
   global user_input,username,userid
   user_input = update.message.text
   username = update.message.from_user.first_name
   userid = update.message.from_user.username
   group_name = update.message.chat.title
   #if group_name == "alertmanager_selfhealing_Test":
   if group_name == os.environ.get("alertmanager_grp"):
     if any(x in userid for x in myList):
         keyboard = [
             [
                 InlineKeyboardButton("quater1", callback_data="2023.q1"),
                 InlineKeyboardButton("quater2", callback_data="2023.q2"),
                 InlineKeyboardButton("quater3", callback_data="2023.q3"),
                 InlineKeyboardButton("quater4", callback_data="2023.q4")
             ]

         ]
         reply_markup = InlineKeyboardMarkup(keyboard)
         update.message.reply_text(f"Please select the quater", reply_markup=reply_markup)
         return PARAMETERS

def boolean_parm(update: Update, context=CallbackContext):
   global quater
   query = update.callback_query
   quater = query.data 
   if quater == "2023.q1" or quater == "2023.q2" or quater == "2023.q3" or quater == "2023.q4":
      keyboard = [
         [
             InlineKeyboardButton("FR", callback_data="telemedia_fr_order_handling=True"),
             InlineKeyboardButton("DTH", callback_data="dth_order_handling=True"),
             InlineKeyboardButton("D2C", callback_data="d2c_order_handling=True"),
             InlineKeyboardButton("B2B", callback_data="b2b_order_handling=True"),           
             InlineKeyboardButton("INSTALL", callback_data="telemedia_install_order_handling=True")           
         ]

      ]
      reply_markup = InlineKeyboardMarkup(keyboard)
      query.edit_message_text(f"Please select LOB",reply_markup=reply_markup) 
      return BOOLENPARAM
   else:
     return ConversationHandler.END
      


def repush_job(update=Update, context=CallbackContext):
 global LOB
 query = update.callback_query
 LOB= query.data
 if LOB == "telemedia_fr_order_handling=True" or LOB == "dth_order_handling=True" or LOB == "d2c_order_handling=True" or LOB == "b2b_order_handling=True" or LOB == "telemedia_install_order_handling=True": 
   last_build_number = requests.get("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/airtelwork-all-in-one-lob-automation/lastBuild/buildNumber") 
   last_build_number = last_build_number.text
   build = requests.post("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/airtelwork-all-in-one-lob-automation/buildWithParameters?postgres_slave_ip=10.241.128.194&postgres_slave_port=5431&quarter={0}&{1}".format(quater,LOB))
   time.sleep(10)
   current_build_number = requests.get("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/airtelwork-all-in-one-lob-automation/lastBuild/buildNumber") 
   current_build_number = current_build_number.text
   print(f'current_build_number {current_build_number}')
   if current_build_number > last_build_number:
     URL= "http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/airtelwork-all-in-one-lob-automation/%s/console"%(current_build_number)
     query.edit_message_text(f"Repush job has been executed by {userid}\n{URL}") 
     return ConversationHandler.END
 else:
     return ConversationHandler.END
