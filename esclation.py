from telegram import Update, message,InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, ConversationHandler, CallbackContext
import configparser
from arw_bot import utils
from base_logger import logger
import os
from settings import __init__




# Stages for conversation handling.
#ASKOPTION,GROUPSOPTIONS,BROADCASTMESSAGE= range(3)

#Parse config from configuration file config.cfg.
def config_parser(key,token):
    try:
        config = configparser.ConfigParser()
        config.read(os.environ.get("broadcast_cfg"))
        return config.get(key,token)
    except Exception as e:
        logger.info("Exception while config parsing.")
        logger.exception(f"Exception: {e}")

#User authentication for /esclation handler.
def user_auth(update: Update, context: CallbackContext):
    global user,name
    user = update.message.chat.username
    name = update.message.chat.first_name
    registeredUser = config_parser('key', 'user')
    try:
        if user is not None:
            if user in registeredUser:
                logger.info(f"Login username: {user}")
                update.message.reply_text(f"Hi User,\nGreetings !!\n\nPlease find the esclation matrix details.\n\n*Business Side SPOC*\n\nTelemedia Install: \nName: Abhishek Shukla\nContact: 919818071347\nEmail addresss: Abhishek.Shukla@airtel.com\n\nTelemedia FR: \nName:Santosh Mamgain \nContact:918826422174,9319760563 \nEmail address:Santosh.Mamgain@airtel.com\n\nDTH: \nName:Ravi Negi,Pratibha Rawat\nContact:919818051376,919871523973\nEmail address:RaviKant.Negi@airtel.com,Pratibha.Rawat@airtel.com \n\nB2B Acquisition: \nName:Anshu Vishnoi,Gaurav Bhandari\nContact:9811354784,7045658239 \nEmail address:anshu.vishnoi@airtel.com,gaurav.bhandari@airtel.com\n\nB2B  Service: \nName:Ojas Nigam\nContact:9755469285\nEmail address:ojas.nigam@airtel.com\n\nD2C: \nName:Anubhav Dixit\nContact:9125112010 \nEmail address:anubhav.dixit@airtel.com\n\nOAOE: \nName:Rahul Jain\nContact:919981766382\nEmail address:rahul1.jain@airtel.com\n\n\n\n*Zero Touch/ACS SPOC*\n\nFirst esclation: \nName: Group Mail D/Janarthanan\nContact: 0124-428232330/7303198772\nEmail address: Server App Support@airtelcom/janarthananlu@airtel.com\n\nSecond esclation: \nName: AshishPuneet/ Ashwani/Nadeem\nContact: 9997010216/ 7988989435/ 72979 97956/ 99192 99786\nEmail address: Ashishl Pandey@airtel.com/vaishali-@airtel.com\n\nThird esclation: \nName: Zeeshan Ali\nContact: 9599068041\nEmail address: zeeshanali@airtel.com\n\nFourth esclation: \nName: Anupama\nContact: 7042169990\nEmail address: anupama@airtel.com\n\nFifth esclation: \nName: Naviul Hasan\nContact: 8800197310\nEmail address: Naviulhasan@airtel.com\n\n\n\n*Map My India*\n\nFirst esclation: \nName: Level 1 (Support Team)\nContact: +91-9999333223\nEmail address: apisupport@mapmyindia.com\n\nSecond esclation: \nName: Abhishek Thakur(Technical Account Manager)\nContact: +91-9760833445\nEmail address: abhishek.thakur@mapmyindia.com\n\nThird esclation: \nName: Puneet Sinha (Business Account Manager)\nContact:+91-9899299099\nEmail address: puneet.sinha@mapmyindia.com\n\nFourth esclation: \nName: Kunal Bharti (AVP Product)\nContact: +91-8527594956\nEmail address: kunal@mapmyindia.com\n\nFifth esclation: \nName: Monika Jaipuriar (Delivery Head)\nContact: +91-11-46009981\nEmail address: monika@mapmyindia.com\n\n sixth esclation: \nName: Sapna Ahuja (COO)\nContact: +91-11-46009903\nEmail address: sapna@mapmyindia.com\n\n*You can check the details below URL also*\nhttps://confluence.airtel.com/pages/viewpage.action?spaceKey=SRE&title=Airtel+Lob%27s+Business+Side+SPOC",parse_mode='Markdown')
            else:
                update.message.reply_text(f"Hi {name},\n You are not authorized to access this bot.\nFor access please share the details on this group : https://t.me/+G4EhgadvLbNkMTVl  in below format:\nTelegram ID = OLMID")
        else:
            update.message.reply_text(f"Please try using commands from bot: https://t.me/request_help_bot")

    except Exception as e:
        logger.info("Exception while user authentication in /str handler.")
        logger.exception(f"Exception: {e}")

