from telegram import Update, message
from telegram.ext import Updater, ConversationHandler, CallbackContext
import configparser
from arw_bot import utils,telegram
from base_logger import logger
import os
from settings import __init__


# Stages for conversation handling.
INCDESCRIPTION,RAISEINC = range(2)

# Authenticate user access on bot to create INC.
def user_auth(update: Update, context: CallbackContext):
    global user,name
    user = update.message.from_user.username
    name = update.message.from_user.first_name
    registeredUser = telegram.config_parser('key', 'user')
    try:
        if user is not None:
            if user in registeredUser:
                logger.info(f"Login username: {user}")
                update.message.reply_text(f"Please Share INCIDENT Short Description")
                return INCDESCRIPTION
            else:
                update.message.reply_text(f"Hi {name},\n you are not authorized to access this bot..\nFor access please share the details on this group : https://t.me/+G4EhgadvLbNkMTVl  in below format:\nTelegram ID = OLMID")
                return ConversationHandler.END
        else:
            update.message.reply_text(f"Please try using commands from bot: https://t.me/request_help_bot")
            return ConversationHandler.END
    except Exception as e:
        logger.exception(f"Exception: {e}")
        return ConversationHandler.END

#Create INC in service now.
def inc_description(update=Update, context=CallbackContext):
    global short_description,employee_id
    employee_id = telegram.config_parser('vars', user)
    try:
        if name is not None:
            short_description = update.message.text
            update.message.reply_text(f"Please Share INCIDENT Long Description")
            return RAISEINC
        else:
            logger.exception(f"Error while fetching description fetching: {short_description}")
            return ConversationHandler.END
    except Exception as e:
        logger.exception(f"Exception: {e}")
        return ConversationHandler.END

def raiseinc(update=Update, context=CallbackContext):
    global long_description,lob_name,assign_group
    try:
        if name is not None:
            long_description = update.message.text
            assign_group="IN_ENCASA_IT_AirtelWork"
            lob_name="DigitalAcquisition"
            inc_no = utils.create_inc(employee_id,assign_group,lob_name,short_description,long_description)
            if inc_no is not None:
                update.message.reply_text(f"Your request has been raised, INC No is: {inc_no}\nWe will contact you soon.\nThanks for using AirtelWork Ops Bot")
                logger.debug(f"{assign_group,lob_name,short_description,long_description}")
                return ConversationHandler.END
            else:
                update.message.reply_text(f"Error while creating INC.\nPlease contact to AW team.\nThanks for using AirtelWork Ops Bot")
                logger.debug(f"{assign_group,lob_name,short_description,long_description}")
                return ConversationHandler.END

        else:
            return ConversationHandler.END
    except Exception as e:
        logger.exception(f"Exception: {e}")
        return ConversationHandler.END
