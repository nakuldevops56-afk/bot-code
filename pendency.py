from telegram import Update, message
from telegram.ext import Updater, ConversationHandler, CallbackContext
from arw_bot import utils
import time
import requests
import psycopg2
import re
from base_logger import logger
import os
from settings import __init__




lob_name_list=['Telemedia install order pendency','Telemedia fr order pendency','Dth order pendency','Nch postpaid quater 2 order pendency','Nch postpaid quater 2 xnet order pendency','Nch prepaid quater 2 order pendency','Nch prepaid quater 2 xnet order pendency','B2b service delivery iwan order pendency','B2b service assurance iwan order pendency','B2b service delivery wireline order pendency','B2b service assurance wireline order pendency','B2b service delivery pri order pendency','D2C created and demographfound order pendency','D2C circle hierarchy manager assigned and TSM assigned order pendency','B2b iwan jeopardy failure order pendency','CHM leads order pendency','b2b acquisition order pendency','B2B Acquisition Last 30 days Online Unallocated Leads']


queries_list=["select count(*) from task where ((status IN ('Installation','Upgradation', 'Shifting Installation','COMPLETE','Sanity Check', 'Disconnection') and (common_details->'commonDetails'->'telemedia'->>'technology')::text = 'FTTH') or (status = 'Task Type Decision'  and one_airtel_suborder = 'false') or (status  = 'Disconnection')) and (common_details->'commonDetails'->'telemedia'->>'allTaskReceived')::boolean = true and operating_boundary_path <@ 'INDIA' and organisation_process_path = 'AIRTEL.TELEMEDIA.INSTALLATION___FAULT_REPAIR' and created_date >= CURRENT_TIMESTAMP - INTERVAL '1 day'", 

"select count(*) from task where task_type='Fault Repair' and organisation_process_path='AIRTEL.TELEMEDIA.INSTALLATION___FAULT_REPAIR'  and created_date>=to_date('28-05-2022','DD-MM-YYYY') and created_date <= current_timestamp - interval '100 minutes' and status in ('SR Received','SR Resolved','Jumpering SR Rescheduled','OSP SR Rescheduled','FR SR Rescheduled','ORT SR Rescheduled','Wiring SR Rescheduled','returnbackdup','Return back to Engineer','SR Forwarded','Forward SR')",

"select count(*) from public.task where organisation_process_path='AIRTEL.DTH.INSTALL_AND_FAULT_REPAIR' and created_date >= CURRENT_TIMESTAMP - INTERVAL '2 day' and order_id IS NOT NULL and status in ('AGENCY_TRANSFERED','PENDING_AGENCY_ALLOCATION','ASM Assigned','CREATED','Slot_Expired','SLOT_BOOKED','ALLOCATED_TO_TERRITORY_SERVICE_MANAGER')and order_id IS NOT NULL",

"select count(*) from task where organisation_process_path = 'AIRTEL.SERVICE.NCH' and sub_product_type = 'Postpaid' and created_date>'2022-04-01' and created_date<'2022-08-01' and status IN ('CREATED','SR RECEIVED','allocate to NPI','SR Received from Source','TSG_NPI_allocation_failed','ServingCellID checkpoint','Source checkpoint')",

"select count(*) from task where organisation_process_path = 'AIRTEL.SERVICE.NCH' and sub_product_type = 'Postpaid' and created_date>'2022-04-01' and created_date<'2022-08-01' and status='AWAITING DETAILS FROM XNET'",

"select count(*) from task where organisation_process_path = 'AIRTEL.SERVICE.NCH'  and sub_product_type = 'Prepaid' and created_date>'2022-04-01' and created_date<'2022-08-01' and status IN ('CREATED','Prepaid,allocate to NPI','Prepaid,SR Bundled','Non Bundled Sr Received','SR Received from Source','Prepaid,Non Bundled SR allocate to NPI ','Network SR,Non Bundled SR allocate to NPI ','Source checkpoint','SR Received from Source','TSG_NPI_allocation_failed','PREPAID,SR RECEIVED','Network SR,SR Bundled')",

"select count(*) from task where organisation_process_path = 'AIRTEL.SERVICE.NCH' and sub_product_type = 'Prepaid' and created_date>'2022-04-01' and created_date<'2022-08-01' and status in ('PREPAID,AWAITING DETAILS FROM XNET','Prepaid,Awaiting details from XNET','Network SR,Awaiting details from XNET','NETWORK SR,AWAITING DETAILS FROM XNET','AWAITING DETAILS FROM XNET')",

"select count(*) from task where organisation_process_path='AIRTEL.B2B.SERVICE_DELIVERY.IWAN' AND status='CREATED'",

"select count(*) from task where organisation_process_path='AIRTEL.B2B.SERVICE_ASSURANCE.IWAN' AND status='CREATED'",

"select count(*) from task where organisation_process_path='AIRTEL.B2B.SERVICE_DELIVERY.WIRELINE' AND status='CREATED'",

"select count(*) from task where organisation_process_path='AIRTEL.B2B.SERVICE_ASSURANCE.WIRELINE' AND status='CREATED'",

"select count(*) from task where organisation_process_path='AIRTEL.B2B.SERVICE_DELIVERY.PRI' AND status='CREATED'",
"SELECT count(*) FROM public.task where organisation_process_path ='AIRTEL.HOMES.ACQUISITION' and lower(status) in ('created','demograph found') and created_date >=current_timestamp - interval '1 day'",
"select count(*) from task_history th where txn_id  in (select txn_id from task t where status in ('Circle Hierarchy Manager Assigned', 'TSM Assigned') and organisation_process_path ='AIRTEL.HOMES.ACQUISITION' and created_date >=current_timestamp - interval '1 day')group by created_date ,order_id having (count(status)=3) order by created_date ,order_id",
"select count(*) from task where organisation_process_path='AIRTEL.B2B.SERVICE_ASSURANCE.IWAN' AND status='jeopardy'",
"select count(*) from task_history th where txn_id  in (select txn_id from task t where status in ('Circle Hierarchy Manager Assigned') and organisation_process_path ='AIRTEL.HOMES.ACQUISITION' and created_date >=current_timestamp - interval '7 day')group by created_date ,order_id having (count(status)=3) order by created_date ,order_id",
"select count(*) from task where created_date is not null and created_date>current_date - 30 and organisation_process_path='AIRTEL.B2B.ACQUISITION' and sub_product_type in ('Lead') and status in ('CREATED','Lead Created') and customer_latitude is not null and parent_correlation_id is null and source_channel not in ('Self Generated','Platinum Account','Focused Account','Competitor Account','Dedicated Account')",
"select count(*)_id from task where created_date is not null and created_date > current_date-30 and organisation_process_path='AIRTEL.B2B.ACQUISITION' and status in ('Lead Qualified') and common_details -> 'commonDetails' -> 'priceAndQuote' ->'ecafOrderId' is not null"]
        

#Get pendency counts.
def get_counts_pendency():
   try:
        all_lob_count_list=[]
        j=0
        for i in range(len(queries_list)):
           session = utils.create_postgres_session().cursor()
           session.execute(queries_list[i])
           response = session.fetchone();
           filter_response = str(response).replace('(','').replace(')','').replace(',','').replace('"','')
           logger.info(f'{lob_name_list[j]}: {filter_response}')
           output=(f'{lob_name_list[j]}: {filter_response}')
           j=j+1
           all_lob_count_list.append(output)
        message="\n".join(all_lob_count_list)
        return message
   except Exception as e:
        logger.info(f'Exception while getting')                
        logger.exception(f"Exception: {e}")


#Send pendency count details to group.
def get_telemedia_order_pendency(update: Update, context: CallbackContext):
        message=get_counts_pendency()
        update.message.reply_text(f"{message}")
        return ConversationHandler.END


#Auto schedule pendency count details to group.
def get_telemedia_order_pendency_autoscheduler(context: CallbackContext):
        message=get_counts_pendency()
        telegram_group_id=os.environ.get("business_group")
        utils.send_notification(message,telegram_group_id)

