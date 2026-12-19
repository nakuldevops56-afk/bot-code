import threading
from telegram.update import Update
from telegram.ext.callbackcontext import CallbackContext
from telegram.ext import Updater, ConversationHandler, CallbackContext
from arw_bot import telegram
import pyotp
import base64
import time
import os
from telegram import *
import requests
from telegram.ext import *
from pymongo import MongoClient
from datetime import datetime, timezone, date, timedelta
import zulu
from integrate import configpa,restartfunc
import fnmatch
from datetime import datetime, timezone, date, timedelta
import zulu
ASKOPTIONRESTART,GROUPSOPTIONRESTART,RANDOMSERVICERESTART,OPTIONSELECTTASKRESTART,ALLSERVICERESTART,OPTIONSELECTALLRESTART,JOBABORTEDRESTART,TESTINPTRESTART,TESTINPTABORTRESTART = range(9)
#uri = "mongodb://mongoadmin:airtel123@10.5.31.145:27017/?authSource=admin&readPreference=primary&appname=MongoDB%20Compass&directConnection=true&ssl=false"
uri = os.environ.get("mongo_uri")
import os
from settings import __init__
import datetime 
user_auth_key=""
list_tst=[]
count=0
counta=0
jenkins_api_prod=os.environ.get("jenkins_api_prod")
microservice_name = ['abacus-flower-service','abacus-listing-service','abacus-reports-service','abacus-service','abacus-streams-service','abacus-worker-service','attendance-manager-service','b2b-acquisition-task-manager-service','b2b-dna-task-manager-service','download-service','drift-service','dpr-service','dth-task-manager-service','emigration-service','honcho-service','kpi-aggregator-service','login-manager-service','map-service','nch-task-manager-service','postmaster-service','rostering-service','skeletor-service','task-manager-service','telemedia-task-manager-service','tenant-service','transporter-service','user-manager-service']

def continue_proc():
                   j = 2
                   while j != 0:
                        os.system(f'/bin/bash /app/integrate/restarttaskstatusall.sh {configpa.configpa.token} {configpa.configpa.chat_id} {jenkins_api_prod}')
                        time.sleep(10)
                        def fnmatch_env(fld,pattern):
                           for files in os.listdir(fld):
                                if fnmatch.fnmatch(files,pattern):
                                     return True

                        if fnmatch_env("/app/integrate", "*restart.txt") is None:
                         j = j+1

t1 = threading.Thread(target=continue_proc)
t1.start()

myList = ['Rohit9011', 'Nakul3620', 'SachinA1p7', 'Saurabh_thakur100', 'surajairtel', 'Rajesh_saini9', 'amit002_pec', 'anurag8909', 'siddh0111', 'Anujmavi03', 'vipin9458', 'pdcdev', 'Karishmasingh12']

def ask_option_restart(update: Update, context: CallbackContext):
  try:
    global user_input,username,userid
    user_input = update.message.text
    username = update.message.from_user.first_name 
    userid = update.message.from_user.username
    olm_id=configpa.configpa.configdata['vars'][userid]
    group_name = update.message.chat.title
    if group_name == os.environ.get("alertmanager_grp"):
      if any(x in userid for x in myList):
           keyboard = [
               [
                   InlineKeyboardButton("30%", callback_data="choice1"),
                   InlineKeyboardButton("50%", callback_data='choice2'),
                   InlineKeyboardButton("100%", callback_data='choice3')
               ]

           ]
           reply_markup = InlineKeyboardMarkup(keyboard)
           update.message.reply_text(f"Please select the restart_percentage", reply_markup=reply_markup)
           return GROUPSOPTIONRESTART
           
  except Exception as e:
        return ConversationHandler.END


t2= threading.Thread(target=ask_option_restart, args=())
t2.start()
def group_option_restart(update=Update, context=CallbackContext):
  try:
    query = update.callback_query
    if query.data == "choice1":
        global restart_percentage
        restart_percentage = "30"
    if query.data == "choice2":
        restart_percentage = "50"
    if query.data == "choice3":
        restart_percentage = "100"
    if query.data == "choice1" or query.data == "choice2" or query.data == "choice3":
        microservice_length = len(microservice_name)
        j = 0
        key = []
        for service in microservice_name:
                if j < microservice_length:
                    key.append(
                        [
                            InlineKeyboardButton(service, callback_data=service)
                        
                        ]
                        
                    )
                j = j+1
        keyborad = key
        reply_markup_random = InlineKeyboardMarkup(keyborad)
        query.edit_message_text(f"Please select the service for restart",reply_markup=reply_markup_random)
        return RANDOMSERVICERESTART
  except Exception as e:
        return ConversationHandler.END

def random_option_restart(update=Update, context=CallbackContext):
  try:
    query = update.callback_query
    global selected_service
    selected_service = query.data
    keyboard = [
                          [
                          InlineKeyboardButton("Yes", callback_data="yesselected"),
                          InlineKeyboardButton("No", callback_data='noselected')
                          ] 
               ]   
    reply_markup_task = InlineKeyboardMarkup(keyboard)
    query.edit_message_text(f"🔔  Restart {selected_service} with restart_percentage {restart_percentage} ", reply_markup=reply_markup_task)
    return OPTIONSELECTTASKRESTART
  except Exception as e:
        return ConversationHandler.END

def abort_option(update=Update, context=CallbackContext):
  try:
    return JOBABORTEDRESTART
  except Exception as e:
        return ConversationHandler.END

def select_option_task_restart(update=Update, context=CallbackContext):
  try:
         query = update.callback_query
         global totp
         query = update.callback_query
         client2 = MongoClient(uri)
         db2 = client2.selfheal_user_auth_keys
         coll2 = db2.user_key
         cursor2 = coll2.find({})
         for doc2 in cursor2:
           if userid == doc2['User Id']:
              global user_auth_key
              user_auth_key=doc2['key']
         if query.data == "yesselected":
          if user_auth_key != "":
              totp = pyotp.TOTP(user_auth_key)
              query.edit_message_text("Please enter otp for verification")
              return TESTINPTRESTART
          elif user_auth_key == "":
              query.edit_message_text("Please register google authentication key")
         elif query.data == "noselected":
              query.edit_message_text(f"Thanks for using bot")
         client2.close()
         return ConversationHandler.END
  except Exception as e:
        return ConversationHandler.END

def select_option_abort(update=Update, context=CallbackContext):
  try:
              query = update.callback_query
              totp = pyotp.TOTP(user_auth_key)
              query.edit_message_text("Please enter OTP for verification")
              global build_number
              build_number = query.data
              return TESTINPTABORTRESTART
  except Exception as e:
        return ConversationHandler.END

def fnmatch_env(fld,pattern):
        for files in os.listdir(fld):
               if fnmatch.fnmatch(files,pattern):
                         return True

def abort_test_pin(update=Update, context=CallbackContext):
  try:
              global count
              if update.message.text == totp.now():
                      update.message.reply_text("OTP has been verified, proceeding with aborting")
                      requests.post(f"http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/%s/{build_number}/stop"%(os.environ.get("jenkins_api_prod")))
                      return ConversationHandler.END
              else:
                       update.message.reply_text(f'Incorrect OTP, please enter correct OTP')
                       count+=1
                       if count == 3:
                         update.message.reply_text(f'Too many attempts try again')
                         return ConversationHandler.END
  except Exception as e:
        return ConversationHandler.END
                          
def current_build_number():
          current_build_number = requests.get("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/AGILE/job/AirtelWork/job/%s/lastBuild/buildNumber"%(os.environ.get("jenkins_api_prod")))
          return current_build_number

def select_option_all(update=Update, context=CallbackContext):
  try:
          query = update.callback_query
          if query.data == "yesselected":
               if stat_deployment is True:
                   context.bot.send_message(configpa.configpa.chat_id,"Please wait....")
                   for service in deploy_microservices:
                             last_build_number = requests.get("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/AGILE/job/AirtelWork/job/%s/lastBuild/buildNumber"%(os.environ.get("jenkins_api_prod")))
                             last_build_number = last_build_number.text
                             build = requests.post("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/%s/buildWithParameters?SERVICE_NAME={0}&RESTART_PERCENTAGE={1}&SKIP_APPROVAL=True".format(selected_service,restart_percentage)%(os.environ.get("jenkins_api_prod")))
                             p = 1
                             while p != 0:
                                   current_build_number = requests.get("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/AGILE/job/AirtelWork/job/%s/lastBuild/buildNumber"%(os.environ.get("jenkins_api_prod")))
                                   current_build_number = current_build_number.text
                                   if current_build_number > last_build_number:
                                        query.edit_message_text(f"Restart jenkins job is executed with build number {current_build_number} for {restart_percentage}% {service} by {userid}",reply_markup=reply_markup_task)
                                        p = 0
                             with open(f"/app/integrate/{service}_build_number_restart.txt",'w') as f:
                                       f.write(current_build_number)
                   j = 2      
                   while j != 0:
                        os.system(f'/bin/bash restarttaskstatusall.sh {configpa.configpa.token} {configpa.configpa.chat_id} {jenkins_api_prod}')

                        def fnmatch_env(fld,pattern):
                           for files in os.listdir(fld):
                                if fnmatch.fnmatch(files,pattern):
                                     return True
                        
                        if fnmatch_env("/app/integrate", "*restart.txt") is None:
                                   break

                        j = j+1

          if query.data == "noselected":
            context.bot.send_message(configpa.configpa.chat_id, "Thanks for using bot")
            return ConversationHandler.END
  except Exception as e:
        return ConversationHandler.END
def dd_tast(update=Update, context=CallbackContext):
  try:
         global counta
         if update.message.text == totp.now():
                   update.message.reply_text(f'OTP has been verified\nPlease wait....')
                   j = 2
                   last_build_number = requests.get("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/%s/lastBuild/buildNumber"%(os.environ.get("jenkins_api_prod")))
                   last_build_number = last_build_number.text
                   build = requests.post("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/%s/buildWithParameters?SERVICE_NAME={0}&RESTART_PERCENTAGE={1}&SKIP_APPROVAL=True".format(selected_service,restart_percentage)%(os.environ.get("jenkins_api_prod")))
                   p = 1
                   while p != 0:
                                   current_build_number = requests.get("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/%s/lastBuild/buildNumber"%(os.environ.get("jenkins_api_prod")))
                                   current_build_number = current_build_number.text
                                   if current_build_number > last_build_number:
                                        URL="http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/%s/%s/console"%(os.environ.get("jenkins_api_prod"),current_build_number)
                                        keyboard = [
                                                [
                                                      InlineKeyboardButton(f"Abort {selected_service}", callback_data=current_build_number)
                                                ]

                                              ]
                                        reply_markup_task = InlineKeyboardMarkup(keyboard)
                                        update.message.reply_text(f"Restart jenkins job is executed with build number {current_build_number} for {restart_percentage}% {selected_service} by {userid}\n{URL})",reply_markup=reply_markup_task)
                                        client = MongoClient(uri)
                                        db = client.selfheal_user_action_records
                                        coll = db.user_action_records
                                        now = datetime.datetime.now()
                                        current_date = now.strftime("%Y-%m-%dT%H:%M:%S")
                                        bot_record = {"user_name":username,"user_id":userid,"service_name":selected_service,"action":"Restart Service","restart percentage":restart_percentage,"annotation": "false","execution_time":current_date,"date": datetime.datetime.utcnow()}
                                        record_id = coll.insert_one(bot_record)
                                        cursor = coll.find({})
                                        for record in cursor:
                                         p = 0
                   with open(f"/app/integrate/{selected_service}_build_number_restart.txt",'w') as f:
                                       f.write(current_build_number)
                   return JOBABORTEDRESTART
         elif update.message.text != totp.now():
               update.message.reply_text("Incorrect otp, please enter correct otp")
               counta+=1
               if counta == 3:
                   update.message.reply_text(f'Too many attempts try again')
                   return ConversationHandler.END
  except Exception as e:
        return ConversationHandler.END

def add_text_message(update, context):
  group_name = update.message.chat.title
  if group_name == "alertmanager_selfhealing_Test":
    if '/label' in update.message.text:
         label_list2.append(update.message.text)

