from telegram import Update
from telegram.ext import CallbackContext

def help(update:Update,context:CallbackContext):
    """Send a message when the command /help is issued."""
    update.message.reply_text(
        "List of commands available:\
        \n/str - To start the bot\
        \n/help - To show this message\
        \n/sr - To create SR in service now\
        \n/inc - To create INC in service now\
        \n/call - To initiate call through Virtual no.\
        \n/open_alerts - To check production environment Open alerts.\
        \n/alerts_history - To check production environment Alerts History.\
        \n/config_history - To check production environment Configuration History.\
        \n/deployment_history - To check production environment Deployment History.\
        \n/pendency - To show the current pendency lob wise",quote=True
    )
