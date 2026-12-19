import time
import requests
import jenkins
import psycopg2
import re
import cx_Oracle
import json
from base_logger import logger
from pymongo import MongoClient
from itertools import count
import datetime
from urllib.parse import quote_plus
import pytz
from datetime import timedelta
import os
from settings import __init__
import socket


request_list = []
request_process = []
#Create jenkins session
def create_jenkins_session():
    try:
        con = jenkins.Jenkins(url=os.environ.get("jenkins_url"), username=os.environ.get("jenkins_user"), password=os.environ.get("jenkins_pass"))
        return con
    except Exception as e:
        logger.info("Exception while creating jenkins session.")
        logger.exception(f"Exception: {e}")

def create_jenkins_session_AWcalling():
    try:
        con = jenkins.Jenkins(url=os.environ.get("jenkins_url_AWcalling"), username=os.environ.get("jenkins_user"), password=os.environ.get("jenkins_pass"))
        return con
    except Exception as e:
        logger.info("Exception while creating jenkins session.")
        logger.exception(f"Exception: {e}")

def isOpen(ip,port):
   s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   try:
      s.connect((ip, int(port)))
      s.shutdown(2)
      return True
   except:
      return False

#Create postgres session.
def create_postgres_session():
    if isOpen(os.environ.get("db_host"),int(os.environ.get("db_port"))) == True:
      try:
        postgres_con = psycopg2.connect(database=os.environ.get("db_name"), user=os.environ.get("db_user"), password=os.environ.get("db_pass"), host=os.environ.get("db_host"), port= int(os.environ.get("db_port")))
        return postgres_con
      except Exception as e:
        logger.info("Exception while creating postgres session.")
        logger.exception(f"Exception: {e}")
    else:
      try:
        postgres_con = psycopg2.connect(database=os.environ.get("db_name"), user=os.environ.get("db_user"), password=os.environ.get("db_pass"), host=os.environ.get("db2_host"), port= int(os.environ.get("db2_port")))
        return postgres_con
      except Exception as e:
        logger.info("Exception while creating postgres session.")
        logger.exception(f"Exception: {e}")


# Trigger build telemedia job in jenkins.
def trigger_jenkins_build_telemedia_job(payload, jobName):
      try:
          build_status = ""
          build_output = ""
          logger.info("+++++++++++++++++++++++++++++++++++++\n")
          logger.info(f'Job Name: {jobName}')
          logger.info(f'Payload: {payload}')
          logger.info("++++++++++++++++++++++++++++++++++++++\n")
          next_build_number = create_jenkins_session().get_job_info(jobName)['nextBuildNumber']
          str_next_build_number=str(next_build_number)
          logger.info(f'main fun next_build_number: {str_next_build_number}')
          status=create_jenkins_session().build_job(name=jobName,parameters=payload)
          str_status=str(status)
          logger.info(f'status_build_id: {str_status}')
          for i in str_status:
               com_str="".join(str_status)
          request_list.append(com_str)
          logger.info(f'{request_list}')
          for j in range(len(request_list)):
                 logger.info(f'{request_list[j]}')
                 mod_status=request_list[j]
                 del request_list[j]
                 logger.info(f'{request_list}')
                 request_process.append(trigger_jenkins_build_telemedia_job_validation(next_build_number,mod_status,jobName))
                 logger.info(f'{request_process}')
          for k in range(len(request_process)):
             build_status,build_output=request_process[k]
             del request_process[k]
             logger.info(f'{request_process}')
             return build_status,build_output
      except Exception as e:
          logger.info(f'job is not processed by list')
          logger.exception(f"Exception: {e}")


# Trigger build telemedia job validation.
def trigger_jenkins_build_telemedia_job_validation(next_build_number,status,jobName):
      try:
          stri_next_build_number=str(next_build_number)
          logger.info(f'validation next build no: {stri_next_build_number}')
          from time import sleep; sleep(60)
          build_info = create_jenkins_session().get_build_info(jobName,next_build_number)
          logger.debug(build_info)
          str_queid=str(build_info['queueId'])
          logger.info(f'queueid: {str_queid}')
          if str_queid == status:
              build_status = build_info['result']
              build_output = build_info['description']
          else:
              build_status = "False"
              build_output = "False"
          return build_status,build_output
      except Exception as e:
          logger.info(f'{jobName} is not triggered successfully')
          logger.exception(f"Exception: {e}")
          return False


#Get order status from postgres.
def get_order_status(order_id):
    try:
        order_status = create_postgres_session().cursor()
        order_status.execute("select one_airtel_suborder from task where order_id = '%s'" % order_id)
        oaoe_result = order_status.fetchone();
        filter_status = (f'"{oaoe_result}"')
        oaoe_result = re.sub('()', '', filter_status).replace('\'','').replace(',','').replace('"','')
        if oaoe_result == "(False)":
          if isOpen(os.environ.get("db_host"),int(os.environ.get("db_port"))) == True:
            order_status.execute("select status from task where order_id = '%s'" % order_id)
            result = order_status.fetchone();
            return result
          else:
            order_status.execute("select status from task where organisation_process_path='AIRTEL.TELEMEDIA.INSTALLATION___FAULT_REPAIR' and created_date>=current_date - 30 and order_id = '%s'" % order_id)
            result = order_status.fetchone();
            return result

        elif oaoe_result == "(True)":
          return oaoe_result

    except Exception as e:
        logger.info(f'Exception while getting order status from postgres.')
        logger.exception(f"Exception: {e}")

#Get LOB name based on order id from postgres.
def get_lob_name(order_id):
    try:
        lob_name = create_postgres_session().cursor()
        lob_name.execute("select airtellob from task where order_id = '%s'" % order_id)
        result = lob_name.fetchone();
        filter_result = str(result)
        updated_result = re.sub('[()]', '', filter_result).replace('\'','').replace(',','').replace('"','')
        return updated_result
    except Exception as e:
        logger.info(f'Exception while getting lob name from postgres.')
        logger.exception(f"Exception: {e}")

#Get order milestone.
def get_order_milestone(order_id):
    try:
        order_milestone = create_postgres_session().cursor()
        order_milestone.execute("select txn_id from task where order_id = '%s'" % order_id)
        txn_id = order_milestone.fetchone();
        if txn_id != None:
           order_milestone.execute("select action , modified_date from task_history where txn_id = '%s'" % txn_id)
           l = []
           for x in order_milestone.fetchall():
                x1 = x[0]
                x2 = x[1].strftime('%d-%m-%Y %H:%M:%S %p')
                y = str(x2)+":"+"   "+str(x1)+","
                l.append(y)
                str1 = ''.join(l)
           order_history=str1.replace(",","\n")
           result = order_history+"\n"+"Order no: "+order_id+",\n""Channel: Airtel Work,\n"
           return result
        else:
           str_txn_id = str(txn_id)
           print (str_txn_id)
           return str_txn_id
    except Exception as e:
        logger.info(f'Exception while getting order milestone.')
        logger.exception(f"Exception: {e}")

#Get order status from OM (OracleDB).
def get_OM_order_status(order_id):
    try:
        con = cx_Oracle.connect('{}/{}@{}:{}/{}'.format(os.environ.get("om_db_user"),os.environ.get("om_db_pass"),os.environ.get("om_db_host"),os.environ.get("om_db_port"),os.environ.get("om_db_name")))
        cursor = con.cursor()
        cursor.execute("SELECT a.stage FROM sgyw.om_status_l3 a where a.crmno = '%s' order by a.PRODUCTNAME desc" % order_id)
        result = cursor.fetchone();
        return result
    except Exception as e:
        logger.info(f'Exception while getting order status from OM.')
        logger.exception(f"Exception: {e}")

#Create SR in service now.
def create_sr(Employee_Id,sr_description_shrt,sr_description,Lob_Name,assign_group):
    try:
        my_headers = {"Accept": "application/json","Content-Type": "application/json"}
        my_data = '{"Agent_ID": "'+Employee_Id+'","Short_Description": "'+sr_description_shrt+'","Description": "'+sr_description+'","Assignment_Group": "'+assign_group+'","LOB": "'+Lob_Name+'"}'
        URL="%s/api/bhai/generic_request_api/create_request"%os.environ.get("servicenow_api_url")
        response = requests.post(URL,headers=my_headers,data=my_data,auth=(os.environ.get("servicenow_api_user"),os.environ.get("servicenow_api_pass")))
        logger.info(response.text)
        json_object = json.loads(response.text)
        result = json_object['result']['Request_Number']
        logger.debug(result)
        return result
    except Exception as e:
        logger.info(f'Exception while creating SR in servicenow.')
        logger.exception(f"Exception: {e}")

#Close SR in service now.
def close_sr(SR_No):
    try:
        logger.debug(SR_No)
        URL="%s/api/bhai/generic_request_api/resolve_request/%s/issue resolve"%(os.environ.get("servicenow_api_url"),SR_No)
        response = requests.put(URL,headers={"Accept":"application/json"},auth=(os.environ.get("servicenow_api_user"),os.environ.get("servicenow_api_pass")))
        logger.debug(response.text)
        json_object = json.loads(response.text)
        result = json_object['result']['Success']
        logger.debug(result)
        return result
    except Exception as e:
        logger.info(f'Exception while closing SR in servicenow.')
        logger.exception(f"Exception: {e}")


#Send the notification
def send_notification(message,telegram_group_id):
    try:
        auth_token=os.environ.get("notification_bot_token")
        #telegram_group_id="-680861790"#bot sr auto server group
        #telegram_group_id="-1001590335844"#sre group
        #telegram_group_id="-634090024"# ghost group
        #telegram_group_id="-696736460"# AirtelWork Business Alerts
        telegram_api_url=f"https://api.telegram.org/bot{auth_token}/sendMessage?chat_id={telegram_group_id}&text={message}"
        try:
            tel_resp=requests.get(telegram_api_url)
        except Exception as e:
            logger.exception(f"Exception: {e}")
        logger.debug(tel_resp.status_code)
        if tel_resp.status_code == 200:
            result = "INFO : Notification has been sent on Telegram"
            bot_output=(f"Details has been sent successfully.\nThanks for using AirtelWork Ops Bot")
            return bot_output
            logger.debug(result)
        else:
            result = "ERROR: Could not send Message"
            logger.debug(result)
    except Exception as e:
        logger.info(f'Exception while sending notification.')
        logger.exception(f"Exception: {e}")



#Send acknowledge to user for request process
def send_acknowledge_requestprocessing(order_id,Employee_Id,name):
    try:
        sr_description_shrt="Sr for auto serve orders"
        sr_description="Request raised by "+name+" for "+order_id
        Lob_Name = get_lob_name(order_id)
        assign_group="IN_ENCASA_IT_AirtelWork_Auto"
        SR_No=create_sr(Employee_Id,sr_description_shrt,sr_description,Lob_Name,assign_group)
        notification_message=(f'{name} has raised the SR: {SR_No}\nLob Name: {Lob_Name}\ndescription: {sr_description}')
        send_notification(notification_message,os.environ.get("sr_auto_servegroup"))
        return SR_No
    except Exception as e:
        logger.info(f'Exception while Send acknowledge to user for request process.')
        logger.exception(f"Exception: {e}")


#Write the bot data in mongodb
def mongodb_write(user_name,group_name,error_message,file,chat_date):
  try:
      conn = MongoClient("mongodb://%s:%s@%s"% (quote_plus(os.environ.get("mongo_user")), quote_plus(os.environ.get("mongo_pass")),os.environ.get("mongo_replicaset_host")),authSource=os.environ.get("mongo_dbname"),authMechanism='SCRAM-SHA-1')
      logger.info(f'Connected successfully!!!')
  except Exception as e:
      logger.info(f'Could not connect to MongoDB')
      logger.exception(f"Exception: {e}")

  # database
  db = conn[os.environ.get("mongo_dbname")]

  # Created or Switched to collection names: bot_data
  collection = db[os.environ.get("mongo_tablename")]
  imagedate_date = chat_date.astimezone(pytz.timezone('asia/kolkata')).strftime("%Y-%m-%d %H:%M:%S")

  bot_record = {"User Name":user_name,"Telegram Group Name":group_name,"Error Message":error_message,"Image Path":file,"createdAt":imagedate_date,"updatedAt":imagedate_date,"date": datetime.datetime.utcnow()}

  # Insert Data
  record_id = collection.insert_one(bot_record)
  logger.info(f'Data inserted with record : {bot_record}')

  # Printing the data inserted
  cursor = collection.find()
  for record in cursor:
      logger.info(f'{record}')


#Read the bot data in mongodb
def mongodb_read():
  try:
      conn = MongoClient("mongodb://%s:%s@%s"% (quote_plus(os.environ.get("mongo_user")), quote_plus(os.environ.get("mongo_pass")),os.environ.get("mongo_replicaset_host")),authSource=os.environ.get("mongo_dbname"),authMechanism='SCRAM-SHA-1')
      logger.info(f'Connected successfully!!!')
  except Exception as e:
      logger.info(f'Could not connect to MongoDB')
      logger.exception(f"Exception: {e}")

  try:
    # database
    db = conn[os.environ.get("mongo_dbname")]

    # Created or Switched to collection names: bot_data
    collection = db[os.environ.get("mongo_tablename")]
    cursor = collection.count_documents({"date" : {"$gte": datetime.datetime.utcnow() - timedelta(minutes=2)}})
    cursor2=collection.delete_many({"date" : {"$lt" : datetime.datetime.utcnow() - timedelta(days=7)}})

    logger.info(f'Total counts: {cursor}')
    return cursor
  except Exception as e:
        logger.info(f'Exception while Send the doc counts.')
        logger.exception(f"Exception: {e}")


def error_notification(group_name):
    ## Read the error images count from mongo db last 1 min
       error_count=mongodb_read()
       critical_group_list=["Airtel Work War Room"]
       try:
         telegram_group_list=[os.environ.get("image_forward_group"),os.environ.get("sre_group")]
         if any(x in group_name for x in critical_group_list):
            if error_count == 1:
                 for i in range(len(telegram_group_list)):
                      send_notification("@surajairtel @siddh0111 please check the issue error counts comes 1 last 1 min on critical groups",telegram_group_list[i])
         elif error_count == 4:
               for i in range(len(telegram_group_list)):
                    send_notification("@surajairtel @siddh0111 please check the issue error counts comes 4 last 1 min critical",telegram_group_list[i])
       except Exception as e:
           logger.info('Error count notidication not send')
           logger.exception(f"Exception: {e}")




#Write the incident data in mongodb
def incident_mongodb_write(chat_date,update_data):
  try:
      conn = MongoClient("mongodb://%s:%s@%s"% (quote_plus(os.environ.get("mongo_user_admin")), quote_plus(os.environ.get("mongo_pass")),os.environ.get("mongo_replicaset_host")),authSource=os.environ.get("mongo_dbname_admin"),authMechanism='SCRAM-SHA-1')
      #conn = MongoClient(os.environ.get("mongo_host"),int(os.environ.get("mongo_port")),username=os.environ.get("mongo_user_admin"),password=os.environ.get("mongo_pass"),authSource=os.environ.get("mongo_dbname"),authMechanism='SCRAM-SHA-1')
      logger.info(f'Connected successfully!!!')
  except Exception as e:
      logger.info(f'Could not connect to MongoDB')
      logger.exception(f"Exception: {e}")

  # database
  db = conn[os.environ.get("mongo_dbname_incident")]

  # Created or Switched to collection names: bot_data
  collection = db[os.environ.get("mongo_tablename_incident")]
  incident_notification_date = chat_date.astimezone(pytz.timezone('asia/kolkata')).strftime("%Y-%m-%d %H:%M:%S")

  bot_record = {"data":update_data,"createdAt":incident_notification_date,"updatedAt":incident_notification_date,"date": datetime.datetime.utcnow()}

  # Insert Data
  record_id = collection.insert_one(bot_record)
  logger.info(f'Data inserted with record : {bot_record}')

  # Printing the data inserted
  cursor = collection.find()
  for record in cursor:
      logger.info(f'{record}')

# Trigger build Initiate Call job in jenkins.
def trigger_jenkins_build_Initiate_Call_job(payload, jobName):
      try:
          build_status = ""
          build_output = ""
          logger.info("+++++++++++++++++++++++++++++++++++++\n")
          logger.info(f'Job Name: {jobName}')
          logger.info(f'Payload: {payload}')
          logger.info("++++++++++++++++++++++++++++++++++++++\n")
          next_build_number = create_jenkins_session_AWcalling().get_job_info(jobName)['nextBuildNumber']
          str_next_build_number=str(next_build_number)
          logger.info(f'main fun next_build_number: {str_next_build_number}')
          status=create_jenkins_session_AWcalling().build_job(name=jobName,parameters=payload)
          str_status=str(status)
          logger.info(f'status_build_id: {str_status}')
          logger.info(f'job is not processed by list {status}')
          return status
      except Exception as e:
          logger.info(f'job is not processed by list')
          logger.exception(f"Exception: {e}")

# To create inc in Airtel work
def create_inc(employee_id,assign_group,lob_name,short_description,long_description):
    try:
        my_headers = {"Accept": "application/json","Content-Type": "application/json"}
        my_data = '{"opened_by": "'+employee_id+'","caller_id": "'+employee_id+'","short_description": "'+short_description+'","description": "'+long_description+'","assignment_group": "'+assign_group+'","lob": "'+lob_name+'","circle": "Airtel Center","application": "Airtel_Work","category": "B2B Acquisition","contact_type": "self-service"}'
        URL="%s/api/bhai/incident_details/create_incident"%os.environ.get("servicenow_api_url")
        response = requests.post(URL,headers=my_headers,data=my_data,auth=(os.environ.get("servicenow_api_user"),os.environ.get("servicenow_api_pass")))
        logger.info(response.text)
        json_object = json.loads(response.text)
        result = json_object['result']['number']
        logger.debug(result)
        return result
    except Exception as e:
        logger.info(f'Exception while creating INC in servicenow.')
        logger.exception(f"Exception: {e}")
