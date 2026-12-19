from telegram import Update, message
from telegram.ext.callbackcontext import CallbackContext
from telegram.ext import Updater, ConversationHandler, CallbackContext
from telegram import *
from telegram.ext import *
from arw_bot import utils
import configparser
import time
import requests
import psycopg2
import re
from base_logger import logger
import os
from settings import __init__
INITIATINGCALL=range(1)


#Parse config from configuration file config.cfg.
def config_parser(key,token):
    try:
        config = configparser.ConfigParser()
        #config.read('config.cfg')
        config.read(os.environ.get("config_cfg"))
        return config.get(key,token)
    except Exception as e:
        logger.info("Exception while config parsing.")
        logger.exception(f"Exception: {e}")

def user_auth(update: Update, context: CallbackContext):
    global user,name,group_name
    user = update.message.from_user.username
    name = update.message.from_user.first_name
    group_name = update.message.chat.title
    registeredUser = config_parser('key', 'user')
    try:
        if group_name == os.environ.get("awcalling_grp"):
            if user in registeredUser:
                logger.info(f"Initiating call")
                logger.info(f"Call Initiate by {user} in {group_name} group")
                update.message.reply_text(f"Please Share Mobile no")
                return INITIATINGCALL
            else:
                update.message.reply_text(f"Hi {name},\n You are not authorized to access this bot.\nFor access please contact with admin team")
                return ConversationHandler.END
        else:
            logger.info(f"Call handler executed in Wrong group")
            return ConversationHandler.END
    except Exception as e:
        logger.info("Exception while authenticate(User and Group) in /call handler.")
        logger.exception(f"Exception: {e}")
        
def InitiatingCall(update: Update, per_message=True, context=CallbackContext):
   global Customer_mobile_no,state,job_name,realno,virtualno
   Customer_mobile_no = update.message.text
   if len(Customer_mobile_no)==10:
       vn=re.fullmatch("[6-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]",Customer_mobile_no)
       if vn!= None:
           realno = config_parser('callingvars', user+'real')
           virtualno = config_parser('callingvars', user+'virtual')
           job_name = "VN_Calling"
           payload = {
               "virual_Number": virtualno,
               "fseNumber": realno,
               "Customer_no": Customer_mobile_no
               }
           job_output = utils.trigger_jenkins_build_Initiate_Call_job(payload=payload, jobName=job_name)
           logger.info(f'Job Output: {job_output}')
           update.message.reply_text(f"Call sucessfully executed on enterted Mobile no : {Customer_mobile_no}")
           return ConversationHandler.END
           
       else:
           update.message.reply_text(f"Please Share Valid Mobile No,\nEnterted Mobile no is : {Customer_mobile_no}")
           return ConversationHandler.END
     
   else:
       update.message.reply_text(f"Please Share 10 Digit Mobile No,\nEnterted Mobile no is : {Customer_mobile_no}")
       return ConversationHandler.END

