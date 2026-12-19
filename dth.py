from telegram import InlineKeyboardButton, InlineKeyboardMarkup,Update, Message ,BotCommand, callbackquery, message
from telegram import bot
from telegram.bot import Bot
from telegram.ext import Updater, ConversationHandler, CallbackQueryHandler, CommandHandler, CallbackContext, MessageHandler, Filters
import jenkins
import logging
import time
import requests
import os
import configparser
import sys
import re
from arw_bot import utils

#dth process
def process(db_status,milestone,request_type,order_id,quater,job_name):
        if db_status == 'ALLOCATED_TO_TERRITORY_SERVICE_MANAGER' or db_status == 'CREATED' or db_status == 'PENDING AGENCY ALLOCATION':         
              payload = {
                 "request_type": request_type,
                 "quater": quater,
                 "leadIds": order_id                
              }
              job_output = utils.trigger_jenkins_build_dth_job(payload=payload, jobName=job_name)
              print(job_output)

              if 'SUCCESS' in job_output:
                   status = utils.get_order_status(order_id)
                   filter_status = (f'"{status}"')
                   updated_db_status = re.sub('[()]', '', filter_status).replace('\'','').replace(',','').replace('"','')
                   bot_output = "Repush done and now order status is " +updated_db_status+"\n"+"if want to raise SR so please enter /sr"
                   return bot_output

              else:
                   bot_output = "We are not able repush this order please contact with sarthak"
                   return bot_output  
