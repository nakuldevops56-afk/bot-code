import os
os.environ['config_cfg']='/app/configfiles/config.cfg'
os.environ['broadcast_cfg']='/app/configfiles/broadcast.cfg'
os.environ['servicenow_api_url']='https://airtel.service-now.com'
os.environ['sr_auto_servegroup']='-680861790'#Bot SR_Auto_Serverd requests Notification
os.environ['mongo_replicaset_host']='10.5.31.144:27017,10.222.234.225:27017/?replicaSet=prod-replication'
os.environ['mongo_user']='bot_mongo'
os.environ['mongo_user_admin']='mongoadmin'
os.environ['mongo_pass']='airtel123'
os.environ['mongo_dbname']='bot_data'
os.environ['mongo_dbname_admin']='admin'
os.environ['mongo_dbname_incident']='incident_data'
os.environ['mongo_tablename']='bot_table'
os.environ['mongo_tablename_incident']='incident_table'
#os.environ['notification_bot_token']='5321942832:AAHyK7CNUlqFj5Wkk3OYqruPUNLLexP2JBE'#AW_Techops_Notification
os.environ['notification_bot_token']='5357688272:AAGHRHq-ApaGfZdT5K5FUu3Qswx0K-EfWfI'#AW_Ops_Bot
os.environ['exception_group']='-644838892'#Arw_ops_bot_exception
os.environ['image_forward_group']='-634090024'#Airtel_ops_bot Ghost
os.environ['sre_group']='-1001590335844'#sre group
os.environ['core_group']='-1001164910468'#core group
os.environ['AlertManager_group_id']='-687666839'#AlertManager_group
os.environ['business_group']='-696736460'#AirtelWork Business Alerts
os.environ['broadcast_group_list']='-1001590335844,-634090024,-1001522067711,-1001579732540,-1001315310808,-1001221643142,-1001378076315,-1001208432767,-1001255618722,-433654726,-1001373255573,-1001278055531,-1001448810334,-617037765,-1001164910468,-689961699,-612783716,-1001278328710,-535125979,-513040762,-484747686,-696736460,-871243617,-1628023833,-4195808585,-989208083,-1510567002,-1378076315,-4132104399,-820258584,-898709112,-2152950626'
os.environ['group_list']='sre group,Airtel_ops_bot Ghost,Airtel Works GTM-Telemedia,OAOE Support group, WORKS | Pan India Rollout,Airtel Work FR_GTM,Airtel Work Field Support Group,Service Assurance -AW -Operational,Airtel Work Broadband war room,DTH Pilot-Airtel Work,War Room -Airtel Work Postpaid ILMS fleet,Mobility Tech Support CFT,Airtel BLACK | Central War Room,Promoter AW roll out,Airtel Work Core Team,Airtel Work War Room,Airtel Works Business Core group,B2B 💼 Acquisition POD,B2B 📦 Delivery POD,Xsafe - GTM,Digital Customer Acquisition,AirtelWork Business Alerts,Coolest Ppl (Digital Acq Ops),Airtel Work L1 Helpdesk,Omnichannel Dedicated Fleet,MUM Prepaid Dedicated Pilot Launch,Xsafe war room,Airtel,DSG acquisition,Circle – AW AV/PV migration issues,Operational Issues – AW Pan India Launch TNG,War Room Store digitisation'
os.environ['incident_data_group_list']='Coolest Ppl (Digital Acq Ops)'
os.environ['order_process_group']='Airtel Works GTM-Telemedia'
os.environ['jenkins_api_prod']='restart-services-okd'
os.environ['jenkins_api_prod_rollback']='revisionRollback'
os.environ['alertmanager_grp']='AW AlertManager Alerts'
os.environ['awcalling_grp']='AW Calling'
os.environ['mongo_uri']='mongodb://mongoadmin:airtel123@10.5.31.144:27017/?authSource=admin&readPreference=primary&appname=MongoDB%20Compass&directConnection=true&ssl=false'


