import os
os.environ['config_cfg']='/app/configfiles/config_dev.cfg'
os.environ['broadcast_cfg']='/app/configfiles/broadcast_dev.cfg'
os.environ['servicenow_api_url']='https://airteluat.service-now.com'
os.environ['sr_auto_servegroup']='-740988345'#Bot SR_Auto_Serverd requests Notification_Dev Environment
os.environ['mongo_replicaset_host']='10.5.31.145:27017,10.222.234.225:27018/?replicaSet=db-replication'
os.environ['mongo_host']='10.5.31.145'
os.environ['mongo_port']='27017'
os.environ['mongo_user']='bot_mongo'
os.environ['mongo_user_admin']='mongoadmin'
os.environ['mongo_pass']='airtel123'
os.environ['mongo_dbname']='bot_data'
os.environ['mongo_dbname_admin']='admin'
os.environ['mongo_dbname_incident']='incident_data'
os.environ['mongo_tablename']='bot_table'
os.environ['mongo_tablename_incident']='incident_table'
os.environ['notification_bot_token']='2033385003:AAGs47LuP4r13EOhq59QAtzGxo5CAvdWAow'#JenkinsBot_bot
os.environ['exception_group']='-641972925'#Arw_ops_bot_exception_dev_env
os.environ['image_forward_group']='-1001622600770'#staging ghost group
os.environ['sre_group']='-1001622600770'#staging ghost group
os.environ['core_group']='-1001622600770'#staging ghost group
os.environ['AlertManager_group_id']='-733383769'#Alert manager test group
os.environ['business_group']='-782157447'#AirtelWork Business Alerts dev_env
os.environ['broadcast_group_list']='-641972925,-1001722154965,-1001622600770,-782157447,-740988345,-641972925,-1001622600770,-782157447,-740988345'#staging ghost group and AirtelWork Business Alerts dev_env
os.environ['group_list']='Arw_ops_bot_exception_dev_env,testing_bot,staging ghost group,AirtelWork Business Alerts dev_env,Bot SR_Auto_Serverd requests Notification_Dev Environment,test1,test2,test3,test4'
os.environ['incident_data_group_list']='testing_bot'
os.environ['order_process_group']='testing_bot'
os.environ['jenkins_api_prod']='restart-services-okd-beta'
os.environ['jenkins_api_prod_rollback']='revisionRollbackbeta'
os.environ['alertmanager_grp']='alertmanager_selfhealing_Test'
os.environ['awcalling_grp']='AW Calling'
os.environ['mongo_uri']='mongodb://mongoadmin:airtel123@10.5.31.145:27017/?authSource=admin&readPreference=primary&appname=MongoDB%20Compass&directConnection=true&ssl=false'































