from telegram import Update, message,InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, ConversationHandler, CallbackContext
import configparser
from arw_bot import utils
from base_logger import logger
import os
from settings import __init__


# Stages for conversation handling.
ASKOPTION,GROUPSOPTIONS,BROADCASTMESSAGE= range(3)


#Parse config from configuration file config.cfg.
def config_parser(key,token):
    try:
        config = configparser.ConfigParser()
        config.read(os.environ.get("broadcast_cfg"))
        return config.get(key,token)
    except Exception as e:
        logger.info("Exception while config parsing.")
        logger.exception(f"Exception: {e}")

#User authentication for /broadcast handler.
def user_auth(update: Update, context: CallbackContext):
    global user,name
    user = update.message.chat.username
    name = update.message.chat.first_name
    registeredUser = config_parser('key', 'user')
    try:
        if user is not None:
            if user in registeredUser:
                logger.info(f"Login username: {user}")
                update.message.reply_text(f"Hi User,\nGreetings !!\n\nPlease input your broadcast message in below format.\n\nImpacted Application(s)\nImpacted LOB\nIssue Description\nIncident Start Time\nNext ETA\nCurrent Action By Team\nIncident Resolved Time\nBridge Initiated(Y/N)\nIncident No\nJourney\n\nExample below:\nImpacted Application(s): airtelwork\nIssue Description:High Response Time Airtel Work \nIncident Start Time: 10:00 am\nNext ETA: 11:00 am\nCurrent Action By Team: airtelwork team\nIncident Resolved Time:11:00 am\nBridge Initiated(Y/N):N\nIncident No:NA")
                return ASKOPTION
            else:
                update.message.reply_text(f"Hi {name},\n You are not authorized to access this bot.\nFor access please share the details on this group : https://t.me/+G4EhgadvLbNkMTVl  in below format:\nTelegram ID = OLMID")
        else:
            update.message.reply_text(f"Please try using commands from bot: https://t.me/request_help_bot")
    except Exception as e:
        logger.info("Exception while user authentication in /str handler.")
        logger.exception(f"Exception: {e}")


#Ask options 
def ask_option(update: Update, context: CallbackContext):
    global user_input,message_id
    user_input = update.message.text
    message_id = update.message.message_id
    keyboard = [
        [
            InlineKeyboardButton("selected group", callback_data="selected"),
            InlineKeyboardButton("All groups", callback_data="all"),

        ]
   ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    update.message.reply_text("which group you want to send message", reply_markup=reply_markup)
    return GROUPSOPTIONS
    



# Broad cast group options.
def groups_options(update: Update, context: CallbackContext):
    query = update.callback_query
    if query.data == "selected":
      group_id_list=list(os.environ.get("broadcast_group_list").split(","))
      group_name_list=list(os.environ.get("group_list").split(","))
      j=0
      key=[]
      for i in group_id_list:
          key.append([InlineKeyboardButton(group_name_list[j], callback_data=i)])
          j=j+1
      keyboard = key
      reply_markup = InlineKeyboardMarkup(keyboard)
      query.edit_message_text("Lets First Choose the groups option", reply_markup=reply_markup)
      return BROADCASTMESSAGE
    elif query.data == "all":
        telegram_group_list=list(os.environ.get("broadcast_group_list").split(","))
    for i in range(len(telegram_group_list)):
         try:
          context.bot.send_message(telegram_group_list[i],user_input).pin(user_input)
         except Exception as e:
          logger.info(f'Exception while getting send message')
          logger.exception(f"Exception: {e}")
          notification_group=os.environ.get("exception_group")
          notification_message=(f'Exception while getting send message\nException: {e}')
          utils.send_notification(notification_message,notification_group)
    query.edit_message_text("Message has been sent to groups")
    return ConversationHandler.END


#Broad cast the message to group.
def broadcast_message(update=Update, context=CallbackContext):
    query = update.callback_query
    group_name= query.data
    telegram_group_list=list(group_name.split(","))
    for i in range(len(telegram_group_list)):
       try:
         context.bot.send_message(telegram_group_list[i],user_input).pin(user_input)
       except Exception as e:
         logger.info(f'Exception while getting send message')
         logger.exception(f"Exception: {e}")
         notification_group=os.environ.get("exception_group")
         notification_message=(f'Exception while getting send message\nException: {e}')
         utils.send_notification(notification_message,notification_group)
    query.edit_message_text("Message has been sent to groups")
    return ConversationHandler.END 
