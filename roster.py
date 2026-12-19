from telegram import Update, message
from telegram.ext import Updater, ConversationHandler, CallbackContext
from pymongo import MongoClient
from datetime import datetime
import time

def get_roster_data(update: Update, context=CallbackContext):
     dt = datetime.now().date()
     Month=dt.strftime('%m')
     Day=dt.strftime('%d')
     Day=int(Day)
     uri = "mongodb://mongoadmin:airtel123@10.5.31.144:27017/?authSource=admin&readPreference=primary&appname=MongoDB%20Compass&directConnection=true&ssl=false"
     client = MongoClient(uri)
     db = client.rosterdata
     collection = db.roster_records
     if Month == "01":
        month="January"
     elif Month == "02":
        month="February"
     elif Month == "03":
        month="March"
     elif Month == "04":
        month="April"
     elif Month == "05":
        month="May"
     elif Month == "06":
        month="June"
     elif Month == "07":
        month="July"
     elif Month == "08":
        month="August"
     elif Month == "09":
        month="September"
     elif Month == "10":
        month="October"
     elif Month == "11":
        month="November"
     elif Month == "12":
        month="December"
     cursor = collection.find({"Month":month,"Date":Day})
     list_roster = []
     for i in cursor:
      Name=i['Name']
      Shift_time=i['Shift time']
      Lob=i['Lob name']
      Telegram_id=i['Telegram id']
      data=(f'NAME: {Name}\nSHIFT TIMING: {Shift_time}\nLOB: {Lob}\nTelegram Id: {Telegram_id}') 
      list_roster.append(data)
     result = '\n\n'.join(list_roster)
     update.message.reply_text(f'Today Roster of SRE\n\n{result}') 

    

