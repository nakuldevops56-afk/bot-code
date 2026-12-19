import threading
import time
import os
from telegram import *
import requests
from telegram.ext import *
from pymongo import MongoClient
from datetime import datetime, timezone, date, timedelta
from telegram.ext import Updater, ConversationHandler, CallbackContext
import zulu
from integrate import configpa
import fnmatch
from datetime import datetime, timezone, date, timedelta
import pyotp
import base64
import os
import datetime
from settings import __init__
ASKOPTIONROLLBACKHUNDERED,GROUPSOPTIONROLLBACKHUNDERED,RANDOMSERVICEROLLBACKHUNDERED,OPTIONSELECTTASKROLLBACKHUNDERED,ALLSERVICEROLLBACKHUNDERED,OPTIONSELECTALLROLLBACKHUNDERED,JOBABORTEDROLLBACKHUNDERED,TESTINPTROLLBACKHUNDERED,TESTINPTABORTROLLBACKHUNDERED = range(9)
three_hours_gap_time = zulu.now() - timedelta(hours=120)
three_hours_gap_time = three_hours_gap_time.astimezone()
updated_three_hours_gap_time = str(three_hours_gap_time).replace(' ','T')
task_build_number = ""
message = []
count=0
counta=0
jenkins_api_prod_rollback=os.environ.get("jenkins_api_prod_rollback")
#uri = "mongodb://mongoadmin:airtel123@10.5.31.144:27017/?authSource=admin&readPreference=primary&appname=MongoDB%20Compass&directConnection=true&ssl=false"
uri = os.environ.get("mongo_uri")
stat_deployment = ""
service_name_last_version = []
service_name_max_stage = []
final_service_name = []
microservice_name = ['abacus-flower-service','abacus-listing-service','abacus-reports-service','abacus-service','abacus-streams-service','abacus-worker-service','attendance-manager-service','b2b-acquisition-task-manager-service','b2b-dna-task-manager-service','download-service','drift-service','dpr-service','dth-task-manager-service','emigration-service','honcho-service','kpi-aggregator-service','login-manager-service','map-service','nch-task-manager-service','postmaster-service','rostering-service','skeletor-service','task-manager-service','telemedia-task-manager-service','tenant-service','transporter-service','user-manager-service']
selected_service =  ""
latest_dep_stage = ""
last_version = ""
latest_version = ""
deploy_microservices = []
client = MongoClient(uri)
deploy_microservices = []
db = client.Deployment_data
coll = db.Deployment_stats
cursor = coll.find({ "$and": [{"deployment_stage": "100%", "deployment_state": "completed","status": "success"},{"deployment_time": {"$gt": updated_three_hours_gap_time}}]}).sort("deployment_time", -1)
for doc in cursor:
   message.append(doc['deployment_time']+"  "+doc['service']+"  "+doc['deployment_stage']+"  "+doc['status']+"  "+doc['version'])
   for i in message:
     global service_name
     service_name = i.split("  ")[1]
     if service_name not in deploy_microservices:
         deploy_microservices.append(service_name)
     deployment_stage = i.split("  ")[2]
     status = i.split("  ")[3]
     version = i.split("  ")[4]
     service_name_last_version = []
     service_name_latest_version = []
     if service_name in deploy_microservices and status == "success":
        service_name_1 = service_name       
        if service_name_1 not in final_service_name:
           final_service_name.append(service_name_1)
        cursor1 = coll.find({"service": service_name_1, "deployment_stage": "100%","deployment_state": "completed","status": "success"}).sort("deployment_time", -1).limit(1)
        for doc in cursor1:
            service_name_last_version.append(doc['previous_version'])
            service_name_latest_version.append(doc['version'])
            service_name_max_stage.append(doc['deployment_stage'])
        if len(service_name_last_version) > 0:
                data = f"{service_name_1},{service_name_last_version[0]},{service_name_latest_version[0]},{service_name_max_stage[0]}"
                with open(f"/app/integrate/{service_name_1}_hundered_rollback.text", 'a') as f:
                          f.write(data+'\n')
                with open(f"/app/integrate/{service_name_1}_hundered_rollback.text", 'r') as fileread, open(f"/app/integrate/{service_name_1}_hundered_rollback_new.text", 'w') as filewrite:
                          lines = fileread.read().splitlines()
                          last_line = lines[-1]
                          filewrite.write(last_line)
client.close()

def continue_proc():
   try:
                   j = 2
                   while j != 0:
                        time.sleep(15)
                        os.system(f'/bin/bash /app/integrate/rollbacktaskstatushunderedall.sh {configpa.configpa.token} {configpa.configpa.chat_id} {jenkins_api_prod_rollback}')
                        def fnmatch_env(fld,pattern):
                           for files in os.listdir(fld):
                                if fnmatch.fnmatch(files,pattern):
                                     return True
                        if fnmatch_env("/app/integrate", "*build.txt") is None:
                                   print("I am inside break")
                        j = j+1
   except Exception as e:
        return ConversationHandler.END
t3 = threading.Thread(target=continue_proc)
t3.start()
myList = ['Rohit9011', 'Nakul3620', 'SachinA1p7', 'Saurabh_thakur100', 'surajairtel', 'Rajesh_saini9', 'amit002_pec', 'anurag8909', 'siddh0111', 'Anujmavi03', 'vipin9458', 'pdcdev', 'Karishmasingh12']

def ask_option(update: Update, context=CallbackContext):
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
                 InlineKeyboardButton("All Services", callback_data="allservice"),
                 InlineKeyboardButton("Particular Service", callback_data='random')
             ]
        
         ]
         reply_markup = InlineKeyboardMarkup(keyboard)
         update.message.reply_text(f"which option you want to select", reply_markup=reply_markup)
         return GROUPSOPTIONROLLBACKHUNDERED

   except Exception as e:
        return ConversationHandler.END

t4 = threading.Thread(target=ask_option,args=())
t4.start()
def group_option(update=Update, context=CallbackContext):
    try:
        query = update.callback_query
        if query.data == "allservice":
             keyboard = [
                  [
                       InlineKeyboardButton("Yes",callback_data="yesselected"),
                       InlineKeyboardButton ("No", callback_data="noselected")
                  ]
              ]
             reply_markup_all = InlineKeyboardMarkup(keyboard)
             all_data = []
             for service in final_service_name:
                  if os.path.exists(f"/app/integrate/{service}_hundered_rollback_new.text"):
                     with open(f"/app/integrate/{service}_hundered_rollback_new.text", 'r') as data:
                       data = data.readlines()
                       for line in data:
                          list_data = line.split(",")
                          latest_dep_stage = list_data[3].strip("%")
                          latest_version = list_data[2]
                          last_version = list_data[1]
                          all_data.append(f'🔔Rollback will be performed on {service} from [{latest_dep_stage} and {latest_version}] to [{last_version}] ')
             query.edit_message_text('\n'.join(all_data), reply_markup=reply_markup_all)
             return OPTIONSELECTALLROLLBACKHUNDERED
        if query.data == "random":
            microservice_length = len(final_service_name)
            j = 0
            key = []
            for serviceName in final_service_name: 
                if j < microservice_length:
                    key.append(
                        [
                            InlineKeyboardButton(serviceName, callback_data=serviceName)
                        
                        ]
                        
                    )
                j = j+1
            keyboard = key
            reply_markup_random = InlineKeyboardMarkup(keyboard)
            query.edit_message_text(f"here are the services",reply_markup=reply_markup_random)
            return RANDOMSERVICEROLLBACKHUNDERED
    except Exception as e:
        return ConversationHandler.END

def random_option(update=Update, context=CallbackContext):
   try:
       query = update.callback_query
       global selected_service
       selected_service = query.data
       if os.path.exists(f"/app/integrate/{selected_service}_hundered_rollback_new.text"):
            with open(f"/app/integrate/{selected_service}_hundered_rollback_new.text", 'r') as data:
                     data = data.readlines()
                     for line in data:
                          list_data = line.split(",")
                          global latest_dep_stage
                          latest_dep_stage = list_data[3].strip("%")
                          global latest_version
                          latest_version = list_data[2]
                          global last_version
                          last_version = list_data[1] 
            keyboard = [
                          [
                          InlineKeyboardButton("Yes", callback_data="yesselected"),
                          InlineKeyboardButton("No", callback_data='noselected')
                          ] 
        
                          ]   
            reply_markup_task = InlineKeyboardMarkup(keyboard)
            query.edit_message_text(f"🔔We are going to rollback from [ {latest_dep_stage}% {latest_version } ] to [ {last_version} ]", reply_markup=reply_markup_task)
            return OPTIONSELECTTASKROLLBACKHUNDERED
   except Exception as e:
        return ConversationHandler.END

def select_option_task(update=Update, context=CallbackContext):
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
              return TESTINPTROLLBACKHUNDERED
          elif user_auth_key == "":
              query.edit_message_text("Please register google authentication key")
         elif query.data == "noselected":
            context.bot.send_message(configpa.configpa.chat_id, text=f"Thanks for using bot")
         client2.close()
  except Exception as e:
        return ConversationHandler.END

def fnmatch_env(fld,pattern):
        for files in os.listdir(fld):
               if fnmatch.fnmatch(files,pattern):
                         return True

def current_build_number():
          current_build_number = requests.get("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/AGILE/job/AirtelWork/job/%s/lastBuild/buildNumber"%(os.environ.get("jenkins_api_prod_rollback")))
          return current_build_number

def select_option_all(update=Update, context=CallbackContext):
   try:
          query = update.callback_query
          if query.data == "yesselected":
               if stat_deployment is True:
                   query.edit_message_text("Please wait....")
                   for service in deploy_microservices:
                             last_build_number = requests.get("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/AGILE/job/AirtelWork/job/%s/lastBuild/buildNumber"%(os.environ.get("jenkins_api_prod_rollback")))
                             last_build_number = last_build_number.text
                             build = requests.post("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/AGILE/job/AirtelWork/job/%s/buildWithParameters?PROJECT=airw&ROLLBACK_TO=100&SERVICE={0}&REVERT_VERSION=v0.0.7&SKIP_APPROVAL=True".format(service)%(os.environ.get("jenkins_api_prod_rollback")))
                             p = 1
                             while p != 0:
                                   current_build_number = requests.get("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/AGILE/job/AirtelWork/job/%s/lastBuild/buildNumber"%(os.environ.get("jenkins_api_prod_rollback")))
                                   current_build_number = current_build_number.text
                                   if current_build_number > last_build_number:
                                        keyboard = [
                                                [
                                                      InlineKeyboardButton(f"Abort {service} [Rollback]", callback_data=current_build_number)
                                                ]
                                              ]
                                        reply_markup_task = InlineKeyboardMarkup(keyboard)
                                        query.edit_message_text(f"{service} jenkins job is executed with build number {current_build_number}",reply_markup=reply_markup_task)
                                        p = 0
                             with open(f"/app/integrate/{service}_hundered_build_number.txt",'w') as f:
                                       f.write(current_build_number)
                             return JOBABORTEDROLLBACKHUNDERED
          if query.data == "noselected":
            query.edit_message_text("Thanks for using bot")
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
              return TESTINPTABORTROLLBACKHUNDERED
   except Exception as e:
        return ConversationHandler.END

def fnmatch_env(fld,pattern):
        for files in os.listdir(fld):
               if fnmatch.fnmatch(files,pattern):
                         return True
             
def abort_test_pin(update=Update, context=CallbackContext):
   try:
              print(f" I am inside abort test pin")
              global count
              if update.message.text == totp.now():
                      update.message.reply_text("OTP has been verified, proceeding with aborting")
                      requests.post(f"http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/AGILE/job/AirtelWork/job/%s/{build_number}/stop"%(os.environ.get("jenkins_api_prod_rollback")))
                      return ConversationHandler.END
              else:
                       update.message.reply_text(f'Incorrect OTP, please enter correct OTP')
                       count+=1
                       if count == 3:
                         update.message.reply_text(f'Too many attempts try again')
                         return ConversationHandler.END
   except Exception as e:
        return ConversationHandler.END

def dd_tast(update=Update, context=CallbackContext):
   try:
         print(f" I am inside abort test pinnn")
         global counta
         if update.message.text == totp.now():
                   update.message.reply_text("OTP has been verified")
                   j = 2
                   update.message.reply_text("Please wait....")
                   last_build_number = requests.get("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/AGILE/job/AirtelWork/job/%s/lastBuild/buildNumber"%(os.environ.get("jenkins_api_prod_rollback")))
                   last_build_number = last_build_number.text
                   build = requests.post("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/AGILE/job/AirtelWork/job/%s/buildWithParameters?PROJECT=airw&ROLLBACK_TO=100&SERVICE={0}&REVERT_VERSION={1}&SKIP_APPROVAL=True".format(selected_service,last_version)%(os.environ.get("jenkins_api_prod_rollback")))
                   p = 1
                   while p != 0:
                                   current_build_number = requests.get("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/AGILE/job/AirtelWork/job/%s/lastBuild/buildNumber"%(os.environ.get("jenkins_api_prod_rollback")))
                                   current_build_number = current_build_number.text
                                   if current_build_number > last_build_number:
                                        URL="http://jenkins-service.airtelworld.in:8080/job/AGILE/job/AirtelWork/job/%s/%s/console"%(os.environ.get("jenkins_api_prod_rollback"),current_build_number)
                                        keyboard = [
                                                [
                                                      InlineKeyboardButton(f"Abort {selected_service}", callback_data=current_build_number)
                                                ]

                                              ]
                                        reply_markup_task = InlineKeyboardMarkup(keyboard)

                                        update.message.reply_text(f"Rollback jenkins job is executed with build number {current_build_number} for {selected_service} by {userid}\n{URL}",reply_markup=reply_markup_task)
                                        client = MongoClient(uri)
                                        db = client.selfheal_user_action_records
                                        coll = db.user_action_records
                                        now = datetime.datetime.now()
                                        current_date = now.strftime("%Y-%m-%dT%H:%M:%S")
                                        bot_record = {"user_name":username,"user_id":userid,"service_name":selected_service,"action":"Rollback Service","annotation": "false","execution_time":current_date,"date": datetime.datetime.utcnow()}
                                        record_id = coll.insert_one(bot_record)
                                        cursor = coll.find({})
                                        p = 0

                   with open(f"/app/integrate/{selected_service}_hundered_build_number.txt",'w') as f:
                                       f.write(current_build_number)
                   return JOBABORTEDROLLBACKHUNDERED
         elif update.message.text != totp.now():
               update.message.reply_text("Incorrect OTP, please enter correct OTP")
               counta+=1
               if counta == 3:
                   update.message.reply_text(f'Too many attempts try again')
                   return ConversationHandler.END
   except Exception as e:
        return ConversationHandler.END
      
