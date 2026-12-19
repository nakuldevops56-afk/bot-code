from telegram import Update, Message, message
from telegram import bot
from telegram.bot import Bot
from telegram.ext import Updater, ConversationHandler, CallbackContext
import configparser
import re
from base_logger import logger
from arw_bot import utils,dth,telemedia,createsr,pendency
import requests # to get image from the web
import shutil # to save it locally
import json
import os
from settings import __init__



# Stages
OrderStatus, RepushProcess = range(2)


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

#User authentication for /str handler.
def user_auth(update: Update, context: CallbackContext):
    global user,name
    user = update.message.chat.username
    name = update.message.chat.first_name
    registeredUser = config_parser('key', 'user')
    try:
        if user is not None:
            if user in registeredUser:
                logger.info(f"Login username: {user}")
                update.message.reply_text(f"Hi {name},\nWelcome to AirtelWork Ops Bot,\nPlease provide the order id to check status.")
                return OrderStatus
            else:
                update.message.reply_text(f"Hi {name},\n You are not authorized to access this bot.\nFor access please share the details on this group : https://t.me/+G4EhgadvLbNkMTVl  in below format:\nTelegram ID = OLMID")
        else:
            update.message.reply_text(f"Please try using commands from bot: https://t.me/request_help_bot")
    except Exception as e:
        logger.info("Exception while user authentication in /str handler.")
        logger.exception(f"Exception: {e}")

#Check order status and respond back to user. Call RepushProcess stage in case repush is required.
def order_status(update=Update, context=CallbackContext, order_no=None) -> None:
    global order_id, db_status, Lob_Name, milestone
    logger.info(f'Entered order_status {order_no}')
    order_id = update.message.text if order_no is None else order_no
    logger.info(f'Order id: {order_id}')
    try:
     status = utils.get_order_status(order_id)
    except Exception as e:
      logger.info("Exception while getting order status.")
      logger.exception(f"Exception: {e}")
    if status != "(True)":
      filter_status = (f'"{status}"')
      db_status = re.sub('()', '', filter_status).replace('\'','').replace(',','').replace('"','')

      #milestone query which will return order flow information.
      if utils.isOpen(os.environ.get("db_host"),int(os.environ.get("db_port"))) == True:
        milestone = utils.get_order_milestone(order_id)
      else:
        milestone = (f"Please check only current status\n")

        
      #Check order lob query.
      Lob_Name = utils.get_lob_name(order_id)

      if db_status != 'None' or milestone != 'None':
         myList = ['(Installation)', '(Upgradation)', '(Task Type Decision)', '(FTTH Installation)', '(Rollback)', '(INCOMPLETE)', '(Incomplete)', '(COMPLETE)', '(Task 1 Completed)', '(Tag Change)', '(Task Cancelled)', '(Task Closed)', '(CHC failure / Zerotouch failure / Voice check failure)', '(Need to close order at AW and move to OSN)', '(ALLOCATED_TO_TERRITORY_SERVICE_MANAGER)', '(Task 2 Completed)', '(Sanity Check)', '(Shifting Installation)', '(Retain Config Engineer)', '(Installation Engineer Onsite)', '(Complete)', '(Copper Installation)', '(FTTH Disconnection)', '(Copper Disconnection)', '(Mesh Order)','()']

         if any(x in db_status for x in myList):
             if order_no is None:
                update.message.reply_text(f"{milestone}Lob Name: {Lob_Name},\nCurrent Order status is: {db_status}\nDo you want to repush?\n Select y/n")
                return RepushProcess
             else:
                return repush_process(update, context, repush_input="y")
         elif db_status == '(Installation Engineer Assigned (Install))':
             if order_no is None:
                 update.message.reply_text(f"Your status is: {db_status},You do not need to repush this order \nThanks for using AirtelWork Ops Bot")
                 return ConversationHandler.END
             else:
                 add_text_message(update, context, f"Your status is: {db_status},You do not need to repush this order \nThanks for using AirtelWork Ops Bot")
         elif db_status == '(Installation Engineer Assignment Failed (Install))':
             if order_no is None:
                 update.message.reply_text(f"Your status is: {db_status},Please check with TL/Dispatcher \nThanks for using AirtelWork Ops Bot")
                 return ConversationHandler.END
             else:
                 add_text_message(update, context, f"Your status is: {db_status},Please check with TL/Dispatcher \nThanks for using AirtelWork Ops Bot")
         elif db_status == 'UPS InstallationInstallation Engineer Assigned':
             if order_no is None:
                 update.message.reply_text(f"Your status is: {db_status},You do not need to repush this order \nThanks for using AirtelWork Ops Bot")
                 return ConversationHandler.END
             else:
                 add_text_message(update, context, f"Your status is: {db_status},You do not need to repush this order \nThanks for using AirtelWork Ops Bot")
         else:
             if order_no is None:
                 update.message.reply_text(f"Your status is: {db_status},You do not need to repush this order \nThanks for using AirtelWork Ops Bot")
                 return ConversationHandler.END
             else:
                 add_text_message(update, context, f"Your status is: {db_status},You do not need to repush this order \nThanks for using AirtelWork Ops Bot")
      else:
         if order_no is None:
             update.message.reply_text(f"This order does not exist")
             return ConversationHandler.END
         else:
             add_text_message(update, context, f"This order does not exist")
    else:
         if order_no is None:
             update.message.reply_text(f"This is OAOE order, we can't directly repush,Please assign parent order in OAOE bin.")
             return ConversationHandler.END
         else:
             add_text_message(update, context, f"This is OAOE order, we can't directly repush,Please assign parent order in OAOE bin.")
       
       



#Repush order
def repush_process(update=Update, context=CallbackContext, repush_input=None) -> None:
     response = update.message.text if repush_input is None else repush_input
     global payload,Employee_Id
     try:
         if db_status == '(Task 2 Completed)':
            request_type = config_parser('vars', Lob_Name+'_request_type_task2completed')
         elif db_status == '(Installation Engineer Onsite)':
            request_type = config_parser('vars', Lob_Name+'_request_type_Installation_Engineer_Onsite')
         elif db_status == '(Retain Config Engineer)':
            request_type = config_parser('vars', Lob_Name+'_request_type_Retain_Config_Engineer')
         else:
            request_type = config_parser('vars', Lob_Name+'_request_type')
         job_name = config_parser('vars', Lob_Name+'_job_name')
         quater = config_parser('vars', 'quater')
     except Exception as e:
        logger.info('Error while config parsing in repush process.')
        logger.exception(f"Exception: {e}")
     try:
         if response == "y" or response == "Y":
                if Lob_Name == 'TELEMEDIA':
                   if repush_input is None:
                       Employee_Id = config_parser('vars', user)
                       logger.info(f'Employee id is: {Employee_Id}')
                       BOT_OUTPUT=telemedia.process(db_status,milestone,request_type,order_id,job_name,name,Employee_Id,update,context)
                       update.message.reply_text(BOT_OUTPUT)
                       update.message.reply_text(f"This order has been succussfully served and SR has auto resolved.\nThanks for using AirtelWork Ops Bot")
                       return ConversationHandler.END
                   else:
                       Employee_Id = "guest"
                       logger.info(f'Employee id is: {Employee_Id}')
                       BOT_OUTPUT=telemedia.process(db_status,milestone,request_type,order_id,job_name,user_name,Employee_Id,update,context)
                       add_text_message(update, context, BOT_OUTPUT)
                elif Lob_Name == 'ACQUISITION':
                   BOT_OUTPUT=dth.process(db_status,milestone,request_type,order_id,quater,job_name)
                   if repush_input is None:
                       update.message.reply_text(BOT_OUTPUT)
                       return ConversationHandler.END
                   else:
                       add_text_message(update, context, BOT_OUTPUT)
         else:
             if repush_input is None:
                 update.message.reply_text(f"Thanks for using AirtelWork Ops Bot")
                 return ConversationHandler.END
     except Exception as e:
        logger.info('Exception while repushing the order.')
        logger.exception(f"Exception: {e}")

#Parse user text on telegram.
def parse_user_message(update, context):
    global user_name,user_id
    order_id = ""
    logger.info(update.message)
    if update.message is not None:
       user_input_text = update.message.text 
       user_name = update.message.from_user.first_name
       user_id = update.message.from_user.username
       chat_date = update.message.date
       chat_id = str(update.message.chat.id)
       group_name = update.message.chat.title
       mod_chat_id  = chat_id.replace("-", "")
       message_id = update.message.message_id
       if mod_chat_id.startswith('100'):
            mod_chat_id = '' + mod_chat_id[3:]
       message_link="https://t.me/c/%s/%s" %(mod_chat_id,message_id)
       group_name = update.message.chat.title
       if group_name == os.environ.get("order_process_group"):
          try:
              for order in user_input_text.split('\n'):
                  order_id = re.findall('[0-9][0-9]-.*\_[0-9]_100[0-9]|[0-9][0-9]-.*\_1_15|21-\d{12}',order)
                  logger.info(f"Order id is: {order_id}")
                  incorrect_order_id = re.findall('[0-9][0-9]-[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]$',order)
                  print(incorrect_order_id)
                  if order_id:
                      logger.debug("parse user message  function")
                      order_status(update, context, order_no=order_id[0])
                  elif incorrect_order_id:
                      update.message.reply_text("share correct order id like '21-19924484444_1_1001' this format")
                    
          except Exception as e:
                  logger.info('Order id not found')
                  logger.exception(f"Exception: {e}")
       incident_group_list=list(os.environ.get("incident_data_group_list").split(","))
       if any(y in group_name for y in incident_group_list):
          try:
                  if 'Live Wire Closure Notification' in user_input_text or 'Live Wire Closure Update' in user_input_text or 'Live Wire Initial & Closure Notification' in user_input_text:
                      incident_data_exp=user_input_text.split("\n")
                      n_lines = 0
                      list_incident_data= list()
                      for line in incident_data_exp:
                          n_lines += 1
                          if 1 == n_lines:
                             continue
                          list_incident_data.append(line) 
                      incident_data=",".join(list_incident_data)
                      update_data=incident_data.split(',Regards,')[0].strip()
                      utils.incident_mongodb_write(chat_date,update_data)
          except Exception as e:
                  logger.info('Issue occurs during insert data in mongo')
                  logger.exception(f"Exception: {e}")

       error_keyword_list=list(os.environ.get("error_keyword").split(","))
       if any(x in user_input_text for x in error_keyword_list):
                    try:
                      #Forward all error images to ghost group
                      context.bot.sendMessage(chat_id=os.environ.get("image_forward_group"),text=user_input_text+"\n"+"\n"+'From group: %s\nFrom user: %s\nMessage link: %s'%(group_name,user_name,message_link))
                    except Exception as e:
                      logger.info('Error text is not forword')
                      notification_message=(f'Error text is not forword\nException: {e}')
                      notification_group=os.environ.get("exception_group")
                      utils.send_notification(notification_message,notification_group)
                      logger.exception(f"Exception: {e}")



          

 
#Parse image text.
def parse_image(update=Update, context=CallbackContext):
    global user_name
    order_id = ""
    parsed_message = ""
    file_id = ""
    #src="/app"
    destination="/app/downloadedimage/"

    if update.message is not None:
      group_name = update.message.chat.title
      group_name_list=list(os.environ.get("group_list").split(","))
      if any(x in group_name for x in group_name_list):
        user_name = update.message.from_user.first_name
        chat_date = update.message.date
        chat_id = str(update.message.chat.id)
        mod_chat_id  = chat_id.replace("-", "")
        message_id = update.message.message_id
        if mod_chat_id.startswith('100'):
             mod_chat_id = '' + mod_chat_id[3:]
        message_link="https://t.me/c/%s/%s" %(mod_chat_id,message_id)
        #if update.message.caption is not None:
        #   caption = update.message.caption
        logger.info(f'{update.message}')
        #Forward all error images to ghost group
        try:
            file_id = context.bot.get_file(update.message.photo[-1].file_id)
            file = context.bot.get_file(update.message.photo[-1].file_id)['file_path']
        except Exception as e:
            logger.exception(f"Exception: {e}")
        logger.info(f'file: {file}')
        logger.info(f'file_id: {file_id}')
        # Set up the image filename
        filename = file.split("/")[-1]
        # Open the url image, set stream to True, this will return the stream content.
        try:
            r = requests.get(file, stream = True)
        except Exception as e:
            logger.exception(f"Exception: {e}")
        # Check if the image was retrieved successfully
        if r.status_code == 200:
            # Set decode_content value to True, otherwise the downloaded image file's size will be zero.
            r.raw.decode_content = True

            # Open a local file with wb ( write binary ) permission.
            with open(filename,'wb') as f:
                shutil.copyfileobj(r.raw, f)
                shutil.move(filename, destination)
            logger.info(f'Image sucessfully Downloaded: {filename}')
        else:
            logger.info(f'Image Couldn\'t be retreived')
        destination=(f'{destination}/{filename}')
        #if caption is not None:
        if update.message.caption is not None:
         caption = update.message.caption
         try:
           context.bot.sendPhoto(chat_id = os.environ.get("image_forward_group"),caption = caption+"\n"+"\n"+'From group: %s\nFrom user: %s\nMessage link: %s'%(group_name,user_name,message_link),photo = open(destination,'rb'))
         except Exception as e:
            logger.exception(f"Exception: {e}")
        else:
         try:
           context.bot.sendPhoto(chat_id = os.environ.get("image_forward_group"),caption = 'From group: %s\nFrom user: %s\nMessage link: %s'%(group_name,user_name,message_link),photo = open(destination,'rb'))
         except Exception as e:
            logger.exception(f"Exception: {e}")
        apicall = "http://10.241.150.109:8084/ocr/extractRawText"
        headers = {
        "Authorization": "Basic dXBjc2VydmljZTpVcGMkMDg2NDI=",
        }
        files = {
            'file': (filename, open(destination,'rb'),'image/jpg'),
        }
        try:
            response = requests.post(apicall, headers=headers, files=files)
            body = json.loads(response.text)
            parsed_message = body['document_response']['result']['text']
            logger.info(f'parsed message: {parsed_message}')
        except Exception as e:
            logger.info('Image parsed api issue')
            notification_message=(f'Parsed API is not working @Nakul6967 please check\n Exception: {e}')
            notification_group=os.environ.get("exception_group")
            utils.send_notification(notification_message,notification_group)
            logger.exception(f"Exception: {e}")
        try:
            if parsed_message != "" or caption is not None:
                error_keyword_list=list(os.environ.get("error_keyword").split(","))
                if any(x in parsed_message or caption for x in error_keyword_list):
                    try:
                      #Forward all error images to ghost group
                      #if caption is not None:
                         #context.bot.sendPhoto(chat_id = os.environ.get("image_forward_group"),caption = caption  +'From group: %s\nFrom user: %s\nMessage link: %s'%(group_name,user_name,message_link),photo = open(destination,'rb'))
                      #else:
                         #context.bot.sendPhoto(chat_id = os.environ.get("image_forward_group"),caption = 'From group: %s\nFrom user: %s\nMessage link: %s'%(group_name,user_name,message_link),photo = open(destination,'rb'))
                      
                      if parsed_message == "" : 
                        #write the error image data in mongo
                        utils.mongodb_write(user_name,group_name,caption,file,chat_date)
                      else:
                        utils.mongodb_write(user_name,group_name,parsed_message,file,chat_date)
                      utils.error_notification(group_name)
                    except Exception as e:
                      logger.info('Error occurs while data process in mongo ')
                      notification_message=(f'Error occurs while data process in mongo @Nakul6967 please check\nException: {e}')
                      notification_group=os.environ.get("exception_group")
                      utils.send_notification(notification_message,notification_group)
                      logger.exception(f"Exception: {e}")

                else:
                    try:   
                       if update.message is not None:
                         group_name = update.message.chat.title
                         if group_name == os.environ.get("order_process_group"):
                           if update.message.caption is not None:
                             #caption = update.message.caption
                             user_name = update.message.from_user.first_name
                             try:
                                for order in caption.split('\n'):
                                  order_id = re.findall('[0-9][0-9]-.*\_[0-9]_100[0-9]|[0-9][0-9]-.*\_1_15' ,order)
                                  logger.info(f"Order id is: {order_id}")
                                  incorrect_order_id = re.findall('[0-9][0-9]-[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]$',order)
                                  if 'order_id is not None' and 'incorrect_order_id is not None':
                                      if order_id:
                                         order_status(update, context, order_no=order_id[0])
                                      elif incorrect_order_id:
                                         update.message.reply_text("share correct order id like '21-19924484444_1_1001' this format")
                             except Exception as e:
                                 logger.info('Order id not found')
                                 logger.exception(f"Exception: {e}")
                           else:
                               for order in parsed_message.split(" "):
                                    order_id = re.findall('[0-9][0-9]-.*\_[0-9]_100[0-9]|[0-9][0-9]-.*\_1_15',order)
                                    #order_id = re.findall('[0-9][0-9]-[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]$',order)
                                    if order_id:
                                       logger.info(f"Order id is: {order_id}")
                                       order_status(update, context, order_no=order_id[0])

                    except Exception as e:
                       logger.info('Parsed order id not found')
                       logger.exception(f"Exception: {e}")

        except Exception as e:
            logger.exception(f"Exception: {e}") 



#Send reply to user.
def add_text_message(update, context, message):
    try:
        if update.message is not None:
            logger.debug("message reply loop")
            update.message.reply_text(message)
        elif update.callback_query is not None:
            logger.debug("message callback loop")
            update.callback_query.message.edit_text(message)
    except Exception as e:
        logger.info('Exception while add_text_message function')
        logger.exception(f"Exception: {e}")
