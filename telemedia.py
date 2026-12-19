from telegram import Update, Message, message
from telegram import bot
from telegram.bot import Bot
import re
from arw_bot import utils, telegram
from base_logger import logger
import os
from settings import __init__


#telemedia process
def process(db_status,milestone,request_type,order_id,job_name,name,Employee_Id,update, context):
    myList = ['(Installation)', '(Upgradation)', '(Task Type Decision)', '(FTTH Installation)', '(Rollback)', '(INCOMPLETE)', '(Incomplete)', '(COMPLETE)', '(Sanity Check)', '(Shifting Installation)', '(Complete)', '(Copper Installation)', '(FTTH Disconnection)', '(Copper Disconnection)','(Mesh Order)']
    if any(x in db_status for x in myList):
        try:
            SR_No=utils.send_acknowledge_requestprocessing(order_id,Employee_Id,name)
            update.message.reply_text(f"Your request is in progress SR:{SR_No}")

            payload = {
                "request_type": request_type,
                "order_id": order_id
            }
            job_output = utils.trigger_jenkins_build_telemedia_job(payload=payload, jobName=job_name)
            logger.info(f'Job Output: {job_output}')
            job_output_result=job_output[0]
            job_output_discription=job_output[1]
            logger.info(job_output_discription)
            if 'success' in job_output_discription:
                status = utils.get_order_status(order_id)
                filter_status = (f'"{status}"')
                updated_db_status = re.sub('()', '', filter_status).replace('\'','').replace(',','').replace('"','')
                bot_output = "Repush has done and Updated order status is:" +updated_db_status+ "\n"+"if there is any concern then raise SR by typing /sr here https://t.me/request_help_bot"
                SR_Close=utils.close_sr(SR_No)
                return bot_output
            elif 'allTaskReceived status is not true' in job_output_discription:
                bot_output="Check with Huawei"
                SR_Close=utils.close_sr(SR_No)
                return bot_output
            elif 'Error while executing curl' in job_output_discription:
                bot_output="Please retry after some time"
                SR_Close=utils.close_sr(SR_No)
                return bot_output
            else:
                bot_output="Repush has done if there is any concern then raise SR by typing /sr here https://t.me/request_help_bot"
                SR_Close=utils.close_sr(SR_No)
                return bot_output
        except Exception as e:
            logger.info('Error while repushing telemedia order.')
            logger.exception(f"Exception: {e}")

    elif db_status == '(Retain Config Engineer)':
        try:
            SR_No=utils.send_acknowledge_requestprocessing(order_id,Employee_Id,name)
            update.message.reply_text(f"Your request is in progress SR:{SR_No}")
            payload = {
                "request_type": request_type,
                "order_id": order_id
            }
            job_output = utils.trigger_jenkins_build_telemedia_job(payload=payload, jobName=job_name)
            logger.info(f'Job Output: {job_output}')
            job_output_result=job_output[0]
            job_output_discription=job_output[1]
            if 'success' in job_output_discription:
                status = utils.get_order_status(order_id)
                filter_status = (f'"{status}"')
                updated_db_status = re.sub('()', '', filter_status).replace('\'','').replace(',','').replace('"','')
                bot_output = "Repush has done and Updated order status is:" +updated_db_status+ "\n"+"if there is any concern then raise SR by typing /sr here https://t.me/request_help_bot"
                SR_Close=utils.close_sr(SR_No)
                return bot_output
            elif 'Error while executing curl' in job_output_discription:
                SR_Close=utils.close_sr(SR_No)
                bot_output="please retry after some time"
                return bot_output
            elif 'No task found for correlation Id' in job_output_discription:
                SR_Close=utils.close_sr(SR_No)
                bot_output="Kindly confirm to user for actual issue"
                return bot_output
            else:
                bot_output="Repush has done if there is any concern then raise SR by typing /sr here https://t.me/request_help_bot"
                SR_Close=utils.close_sr(SR_No)
                return bot_output
        except Exception as e:
            logger.info('Error while repushing telemedia order during state Retain Config Engineer.')
            logger.exception(f"Exception: {e}")

    elif db_status == '(Installation Engineer Onsite)':
        try:
            SR_No=utils.send_acknowledge_requestprocessing(order_id,Employee_Id,name)
            update.message.reply_text(f"Your request is in progress SR:{SR_No}")
            payload = {
                "request_type": request_type,
                "order_id": order_id
            }
            job_output = utils.trigger_jenkins_build_telemedia_job(payload=payload, jobName=job_name)
            logger.info(f'Job Output: {job_output}')
            job_output_result=job_output[0]
            job_output_discription=job_output[1]
            if 'success' in job_output_discription:
                status = utils.get_order_status(order_id)
                filter_status = (f'"{status}"')
                updated_db_status = re.sub('()', '', filter_status).replace('\'','').replace(',','').replace('"','')
                bot_output = "Repush has done and Updated order status is:" +updated_db_status+ "\n"+"if there is any concern then raise SR by typing /sr here https://t.me/request_help_bot"
                SR_Close=utils.close_sr(SR_No)
                return bot_output
            elif 'No task found for correlation Id' in job_output_discription:
                SR_Close=utils.close_sr(SR_No)
                bot_output="Kindly confirm to user for actual issue"
                return bot_output
            elif 'Error while executing curl' in job_output_discription:
                SR_Close=utils.close_sr(SR_No)
                bot_output="please retry after some time"
                return bot_output
            else:
                bot_output="Repush has done if there is any concern then raise SR by typing /sr here https://t.me/request_help_bot"
                SR_Close=utils.close_sr(SR_No)
                return bot_output
        except Exception as e:
            logger.info('Error while repushing telemedia order during state Installation Engineer Onsite.')
            logger.exception(f"Exception: {e}")

    elif db_status == '()':
        try:
            SR_No=utils.send_acknowledge_requestprocessing(order_id,Employee_Id,name)
            bot_output="Repush by GIS"
            SR_Close=utils.close_sr(SR_No)
            return bot_output
        except Exception as e:
            logger.info('Error while repushing telemedia order during state ().')
            logger.exception(f"Exception: {e}")

    elif db_status == '(Task 1 Completed)' or db_status == '(Tag Change)':
        try:
            SR_No=utils.send_acknowledge_requestprocessing(order_id,Employee_Id,name)
            if utils.isOpen(os.environ.get("om_db_host"),int(os.environ.get("om_db_port"))) == True:
              om_status = utils.get_OM_order_status(order_id)
              filter_om_status = (f'"{om_status}"')
              update_om_status = re.sub('()', '', filter_om_status).replace('\'','').replace(',','').replace('"','')
              logger.info(f'OM Status: {update_om_status}')
              if update_om_status == '(Resource Configuration)':
                 bot_output = "Check with GIS"
                 SR_Close=utils.close_sr(SR_No)
                 return bot_output
              elif update_om_status == '(CPE Reservation)':
                 bot_output = "You need to raise sr for this order by typing /sr here https://t.me/request_help_bot"
                 SR_Close=utils.close_sr(SR_No)
                 return bot_output
              else:
                 bot_output = "Your OM status is:"+update_om_status+", Please try when the OM status will change"
                 SR_Close=utils.close_sr(SR_No)
                 return bot_output
            else:
                 bot_output = "This order is not process now due to om tool is down now"
                 return bot_output
             
        except Exception as e:
            logger.info('Error while repushing telemedia order during state OM Status.')
            logger.exception(f"Exception: {e}")

    elif db_status == '(Task 2 Completed)':
        try:
            SR_No=utils.send_acknowledge_requestprocessing(order_id,Employee_Id,name)
            update.message.reply_text(f"Your request is inprocess SR:{SR_No}")
            payload = {
               "request_type": request_type,
               "order_id": order_id
            }
            job_output = utils.trigger_jenkins_build_telemedia_job(payload=payload, jobName=job_name)
            logger.info(f'Job Output: {job_output}')
            job_output_result=job_output[0]
            job_output_discription=job_output[1]
            logger.debug(job_output_discription)
            if 'success' in job_output_discription:
               bot_output = "Repush has done and Updated order status is:" +updated_db_status+ "\n"+"if there is any concern then raise SR by typing /sr here https://t.me/request_help_bot"
               SR_Close=utils.close_sr(SR_No)
               return bot_output
            elif 'Unable to perform updateOM task for order,error received can not find the corresponding workticket' in job_output_discription:
               bot_output="Ask FSE to raise ticket with Huawei for manual closure."
               SR_Close=utils.close_sr(SR_No)
               return bot_output
            elif 'No task found for correlation Id' in job_output_discription:
               bot_output="Kindly confirm to user for actual issue."
               SR_Close=utils.close_sr(SR_No)
               return bot_output
            elif 'Error while executing curl' in job_output_discription:
               SR_Close=utils.close_sr(SR_No)
               bot_output="please retry after some time"
               return bot_output
            else:
               bot_output="Repush has done if there is any concern then raise SR by typing /sr here https://t.me/request_help_bot"
               SR_Close=utils.close_sr(SR_No)
               return bot_output
        except Exception as e:
            logger.info('Error while repushing telemedia order during state Task 2 Completed.')
            logger.exception(f"Exception: {e}")

    elif db_status == '(Task Cancelled)':
        try:
            SR_No=utils.send_acknowledge_requestprocessing(order_id,Employee_Id,name)
            bot_output="Your Task is already  Cancelled"
            SR_Close=utils.close_sr(SR_No)
            return bot_output
        except Exception as e:
            logger.info('Error while repushing telemedia order during state Task Cancelled.')
            logger.exception(f"Exception: {e}")

    elif db_status == '(Task Completed)':
        try:
            SR_No=utils.send_acknowledge_requestprocessing(order_id,Employee_Id,name)
            bot_output="Task is already closed"
            SR_Close=utils.close_sr(SR_No)
            return bot_output
        except Exception as e:
            logger.info('Error while repushing telemedia order during state Task Completed.')
            logger.exception(f"Exception: {e}")

    elif db_status == '(CHC failure / Zerotouch failure / Voice check failure)':
        try:
            SR_No=utils.send_acknowledge_requestprocessing(order_id,Employee_Id,name)
            bot_output="Check with NOC"
            SR_Close=utils.close_sr(SR_No)
            return bot_output
        except Exception as e:
            logger.info('Error while repushing telemedia order during state CHC failure / Zerotouch failure / Voice check failure.')
            logger.exception(f"Exception: {e}")

    elif db_status == '(Need to close order at AW and move to OSN)':
        try:
            SR_No=utils.send_acknowledge_requestprocessing(order_id,Employee_Id,name)
            bot_output="You need to rasie SR for this order by typing /sr here https://t.me/request_help_bot"
            SR_Close=utils.close_sr(SR_No)
            return bot_output
        except Exception as e:
            logger.info('Error while repushing telemedia order during state Need to close order at AW and move to OSN.')
            logger.exception(f"Exception: {e}")

    else:
        try:
            bot_output="Order is already in"+db_status+" "+"state"+"\n"+"Thanks for using AirtelWork Ops Bot"
            SR_Close=utils.close_sr(SR_No)
        except Exception as e:
            logger.info('Error while repushing telemedia order else condition.')
            logger.exception(f"Exception: {e}")
    return bot_output
