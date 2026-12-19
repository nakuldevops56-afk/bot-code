from telegram import Update, message
from telegram.ext import Updater, ConversationHandler, CallbackContext
import configparser
from arw_bot import utils,dth,telemedia,telegram
from base_logger import logger
import os
from settings import __init__


# Stages for conversation handling.
SRDESCRIPTION = range(1)

# Authenticate user access on bot to create SR in SNOW.
def user_auth(update: Update, context: CallbackContext):
    global user,name
    user = update.message.chat.username
    name = update.message.chat.first_name
    registeredUser = telegram.config_parser('key', 'user')
    try:
        if user is not None:
            if user in registeredUser:
                logger.info(f"Login username: {user}")
                update.message.reply_text(f"Hi User,\nGreetings !!\n\nPlease input your concern in below format.\nYour Mobile no\nOrder Id\nLOB\nWhat do you want with order Id?\n\nExample below:\n9898676765\n21-15815234296_1_1001\nTelemedia\nRepush")
                return SRDESCRIPTION
            else:
                update.message.reply_text(f"Hi {name},\n you are not authorized to access this bot..\nFor access please share the details on this group : https://t.me/+G4EhgadvLbNkMTVl  in below format:\nTelegram ID = OLMID")
        else:
            update.message.reply_text(f"Please try using commands from bot: https://t.me/request_help_bot")
    except Exception as e:
        logger.exception(f"Exception: {e}")

#Create SR in service now.
def sr_description(update=Update, context=CallbackContext):
    global sr_description,sr_no
    try:
        employee_id = telegram.config_parser('vars', user)
        user_input = update.message.text
        if user_input is not None:
            try:
                contact_no=user_input.splitlines()[0]
                order_id=user_input.splitlines()[1]
                sr_description_shrt = user_input.splitlines()[3]
                sr_description = sr_description_shrt+" "+order_id+",  "+"user contact no: "+contact_no
                lob_name = utils.get_lob_name(order_id)
                assign_group="IN_ENCASA_IT_AirtelWork"
                logger.debug(f"order_id,sr_description_shrt,sr_description,lob_name")
            except Exception as e:
                logger.exception(f"Exception: {e}")
                update.message.reply_text(f"Please provide the input in correct format.\nUse /sr again to raise the SR.")
                return ConversationHandler.END
        sr_no = utils.create_sr(employee_id,sr_description_shrt,sr_description,lob_name,assign_group)
        update.message.reply_text(f"Your request has been raised, SR No is: {sr_no}\nWe will contact you soon.\nThanks for using AirtelWork Ops Bot")
        notification_message=(f'{name} has raised the SR: {sr_no}\nLob Name: {lob_name}\ndescription: {sr_description}')
        utils.send_notification(notification_message,os.environ.get("sr_auto_servegroup"))
        return ConversationHandler.END
    except Exception as e:
        logger.exception(f"Exception: {e}")
        return ConversationHandler.END
