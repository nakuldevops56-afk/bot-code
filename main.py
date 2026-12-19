from arw_bot import telegram,utils,createsr,pendency,auto_repush
from arw_bot.commands import help,broadcast,esclation,roster,call,createinc,alerts,config_stats,deployment_stats
from integrate import allfunc,restartfunc
import configparser
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters,ConversationHandler, CallbackContext,CallbackQueryHandler
from telegram import InlineKeyboardButton, InlineKeyboardMarkup,Update, Message ,BotCommand, callbackquery, message
import time
import threading
import datetime
from keyregister import key
from repush_pendency import repush
from integrate import hunderedfunc
# Stages
OrderStatus, RepushProcess = range(2)
SRDESCRIPTION= range(1)
ASKOPTION,GROUPSOPTIONS,BROADCASTMESSAGE= range(3)
ASKOPTIONROLLBACK,GROUPSOPTIONROLLBACK,RANDOMSERVICEROLLBACK,OPTIONSELECTTASKROLLBACK,ALLSERVICEROLLBACK,OPTIONSELECTALLROLLBACK,JOBABORTEDROLLBACK,TESTINPTROLLBACK,TESTINPTABORTROLLBACK = range(9)
ASKOPTIONROLLBACKHUNDERED,GROUPSOPTIONROLLBACKHUNDERED,RANDOMSERVICEROLLBACKHUNDERED,OPTIONSELECTTASKROLLBACKHUNDERED,ALLSERVICEROLLBACKHUNDERED,OPTIONSELECTALLROLLBACKHUNDERED,JOBABORTEDROLLBACKHUNDERED,TESTINPTROLLBACKHUNDERED,TESTINPTABORTROLLBACKHUNDERED = range(9)
ASKOPTIONRESTART,GROUPSOPTIONRESTART,RANDOMSERVICERESTART,OPTIONSELECTTASKRESTART,ALLSERVICERESTART,OPTIONSELECTALLRESTART,JOBABORTEDRESTART,TESTINPTRESTART,TESTINPTABORTRESTART = range(9)
PARAMETERS,BOOLENPARAM=range(2)
ALERTS = range(1)
CONFIG_DATA = range(1)
DEPLOYMENT_DATA = range(1)
INITIATINGCALL=range(1)
INCDESCRIPTION,RAISEINC= range(2)
Conversiontimeout=30


import os
from settings import __init__

def timeout(update, context):
   update.message.reply_text('Conversion has ended due to user inactivity.\n Thanks for using Airtel Work Ops bot')

def main():
    token = telegram.config_parser('key', 'token')
    updater = Updater(token)
    # Get the dispatcher to register handlers
    dispatcher = updater.dispatcher
    # Initilize job queue
    jobqueue = updater.job_queue
    jobqueue.run_repeating(pendency.get_telemedia_order_pendency_autoscheduler,interval=1800, last=datetime.time(hour=17, minute=0, second=0), first=datetime.time(hour=1, minute=30, second=0))
    jobqueue.run_repeating(auto_repush.auto_repush,interval=300)

    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("str", telegram.user_auth)],
        states={
             OrderStatus: [MessageHandler(Filters.text, telegram.order_status,run_async=True)],
             RepushProcess: [MessageHandler(Filters.text, telegram.repush_process,run_async=True)]
        },
        fallbacks=[CommandHandler("str", telegram.user_auth)],

)


    conv_handler2 = ConversationHandler(
        entry_points=[CommandHandler("sr", createsr.user_auth)],
        states={
             SRDESCRIPTION: [MessageHandler(Filters.text,createsr.sr_description,run_async=True)]
        },
        fallbacks=[CommandHandler("sr", createsr.user_auth)],

)

    conv_handler3 = ConversationHandler(
        entry_points=[CommandHandler("broadcast", broadcast.user_auth)],
        states={
             ASKOPTION: [MessageHandler(Filters.text,broadcast.ask_option)],
             GROUPSOPTIONS: [CallbackQueryHandler(broadcast.groups_options)],
             BROADCASTMESSAGE: [CallbackQueryHandler(broadcast.broadcast_message)]
        },
        fallbacks=[CommandHandler("broadcast", broadcast.user_auth)],

)


    conv_handler4 = ConversationHandler(entry_points=[CommandHandler('rollback',allfunc.ask_option)],
                     states={
                             GROUPSOPTIONROLLBACK: [CallbackQueryHandler(allfunc.group_option)],
                             RANDOMSERVICEROLLBACK: [CallbackQueryHandler(allfunc.random_option)],
                             ALLSERVICEROLLBACK: [CallbackQueryHandler(allfunc.group_option)],
                             OPTIONSELECTTASKROLLBACK: [CallbackQueryHandler(allfunc.select_option_task)],
                             OPTIONSELECTALLROLLBACK: [CallbackQueryHandler(allfunc.select_option_all)],
                             TESTINPTROLLBACK: [MessageHandler(Filters.text, allfunc.dd_tast, run_async=True)],
                             TESTINPTABORTROLLBACK: [MessageHandler(Filters.text, allfunc.abort_test_pin,run_async=True)],
                             JOBABORTEDROLLBACK: [CallbackQueryHandler(allfunc.select_option_abort)]
    },
    fallbacks=[CommandHandler("rollback",allfunc.ask_option)],per_message=False)

    conv_handler7 = ConversationHandler(entry_points=[CommandHandler('rollback100',hunderedfunc.ask_option)],
                     states={
                             GROUPSOPTIONROLLBACKHUNDERED: [CallbackQueryHandler(hunderedfunc.group_option)],
                             RANDOMSERVICEROLLBACKHUNDERED: [CallbackQueryHandler(hunderedfunc.random_option)],
                             ALLSERVICEROLLBACKHUNDERED: [CallbackQueryHandler(hunderedfunc.group_option)],
                             OPTIONSELECTTASKROLLBACKHUNDERED: [CallbackQueryHandler(hunderedfunc.select_option_task)],
                             OPTIONSELECTALLROLLBACKHUNDERED: [CallbackQueryHandler(hunderedfunc.select_option_all)],
                             TESTINPTROLLBACKHUNDERED: [MessageHandler(Filters.text, hunderedfunc.dd_tast)],
                             TESTINPTABORTROLLBACKHUNDERED: [MessageHandler(Filters.text, hunderedfunc.abort_test_pin, run_async=True)],
                             JOBABORTEDROLLBACKHUNDERED: [CallbackQueryHandler(hunderedfunc.select_option_abort)]
    },
    fallbacks=[CommandHandler("rollback100",hunderedfunc.ask_option)],per_message=False)

    conv_handler5 = ConversationHandler(entry_points=[CommandHandler('restart',restartfunc.ask_option_restart)],
                     states={
                             GROUPSOPTIONRESTART: [CallbackQueryHandler(restartfunc.group_option_restart)],
                             RANDOMSERVICERESTART: [CallbackQueryHandler(restartfunc.random_option_restart)],
                             OPTIONSELECTTASKRESTART: [CallbackQueryHandler(restartfunc.select_option_task_restart)],
                             TESTINPTRESTART: [MessageHandler(Filters.text, restartfunc.dd_tast)],
                             TESTINPTABORTRESTART: [MessageHandler(Filters.text, restartfunc.abort_test_pin,run_async=True)],
                             JOBABORTEDRESTART: [CallbackQueryHandler(restartfunc.select_option_abort)]
    },
    fallbacks=[CommandHandler("restart",restartfunc.ask_option_restart)],per_message=False)


    conv_handler6 = ConversationHandler(
        entry_points=[CommandHandler('repush',repush.pendency_repush)],
        states={
             PARAMETERS: [CallbackQueryHandler(repush.boolean_parm)],
             BOOLENPARAM: [CallbackQueryHandler(repush.repush_job)]
        },
        fallbacks=[CommandHandler('repush',repush.pendency_repush)],

)

    conv_handler8 = ConversationHandler(
        entry_points=[CommandHandler('call',call.user_auth)],
        states={
             INITIATINGCALL: [MessageHandler(Filters.text,call.InitiatingCall,)],
             ConversationHandler.TIMEOUT: [MessageHandler(Filters.text | Filters.command, timeout)]
        },
        fallbacks=[CommandHandler('call',call.user_auth)],
        conversation_timeout=Conversiontimeout
        

)
    conv_handler9 = ConversationHandler(
        entry_points=[CommandHandler("inc", createinc.user_auth)],
        states={
             INCDESCRIPTION: [MessageHandler(Filters.text,createinc.inc_description,run_async=True)],
             RAISEINC: [MessageHandler(Filters.text,createinc.raiseinc)],
             ConversationHandler.TIMEOUT: [MessageHandler(Filters.text | Filters.command, timeout)]
        },
        fallbacks=[CommandHandler("inc", createinc.user_auth)],
        conversation_timeout=Conversiontimeout
)

    conv_handler10 = ConversationHandler(
        entry_points=[CommandHandler("alerts_history", alerts.user_auth)],
        states={
             ALERTS: [MessageHandler(Filters.text,alerts.read)],
        },
        fallbacks=[CommandHandler("alerts_history", alerts.user_auth)],

)

    conv_handler11 = ConversationHandler(
        entry_points=[CommandHandler("config_history", config_stats.user_auth)],
        states={
             CONFIG_DATA: [MessageHandler(Filters.text,config_stats.config_data)],
        },
        fallbacks=[CommandHandler("config_history", config_stats.user_auth)],

)

    conv_handler12 = ConversationHandler(
        entry_points=[CommandHandler("deployment_history", deployment_stats.user_auth)],
        states={
             DEPLOYMENT_DATA: [MessageHandler(Filters.text,deployment_stats.deployment_data)],
        },
        fallbacks=[CommandHandler("deployment_history", deployment_stats.user_auth)],

)



    dispatcher.add_handler(CommandHandler("pendency",pendency.get_telemedia_order_pendency))
    dispatcher.add_handler(CommandHandler("roster",roster.get_roster_data))
    dispatcher.add_handler(CommandHandler("esclation",esclation.user_auth))
    dispatcher.add_handler(CommandHandler("help",help.help))
    dispatcher.add_handler(CommandHandler('key',key.test))
    dispatcher.add_handler(CommandHandler('open_alerts',alerts.open_alerts))
    dispatcher.add_handler(conv_handler12)
    dispatcher.add_handler(conv_handler11)
    dispatcher.add_handler(conv_handler10)
    dispatcher.add_handler(conv_handler9)
    dispatcher.add_handler(conv_handler8)
    dispatcher.add_handler(conv_handler7,2)
    dispatcher.add_handler(conv_handler6)
    dispatcher.add_handler(conv_handler5,4)
    dispatcher.add_handler(conv_handler4,5)
    dispatcher.add_handler(conv_handler3)
    dispatcher.add_handler(conv_handler2)
    dispatcher.add_handler(conv_handler)
    dispatcher.add_handler(MessageHandler(Filters.text, telegram.parse_user_message,run_async=True))
    #dispatcher.add_handler(MessageHandler(Filters.text, restartfunc.add_text_message))
    #dispatcher.add_handler(MessageHandler(Filters.text, incidentdata.parse_user_message,run_async=True))
    dispatcher.add_handler(MessageHandler(Filters.photo, telegram.parse_image,run_async=True))


    # Start the Bot
    updater.start_polling()

    # Run the bot until the you presses Ctrl-C or the process receives SIGINT,
    # SIGTERM or SIGABRT. This should be used most of the time, since
    # start_polling() is non-blocking and will stop the bot gracefully.
    updater.idle()

if __name__ == '__main__':
     main()

