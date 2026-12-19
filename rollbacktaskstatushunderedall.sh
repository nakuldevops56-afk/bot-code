#!/bin/bash

declare -a arr=('abacus-flower-service' 'abacus-listing-service' 'abacus-reports-service' 'abacus-service' 'abacus-streams-service' 'abacus-worker-service' 'attendance-manager-service' 'b2b-acquisition-task-manager-service' 'b2b-dna-task-manager-service' 'download-service' 'drift-service' 'dpr-service' 'dth-task-manager-service' 'emigration-service' 'honcho-service' 'kpi-aggregator-service' 'login-manager-service' 'map-service' 'nch-task-manager-service' 'postmaster-service' 'rostering-service' 'skeletor-service' 'task-manager-service' 'telemedia-task-manager-service' 'tenant-service' 'transporter-service' 'user-manager-service')

for service in "${arr[@]}"
do

#   echo $service 
   if [[ -f "/app/integrate/${service}_hundered_build_number.txt" ]]
   then
         while IFS= read -r line || [ -n "$line" ]
         do
                  task_bld_num=$line
         done < "/app/integrate/${service}_hundered_build_number.txt"
         buildstatus=$(curl -s "http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/AGILE/job/AirtelWork/job/$3/${task_bld_num}/consoleText" | grep "Finished" | awk -F':' '{print $3}' | awk -F']' '{print $2}' | xargs)
         buildhealth=$(curl -s "http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/AGILE/job/AirtelWork/job/$3/${task_bld_num}/consoleText" | grep "Finished" | awk -F':' '{print}' | awk -F']' '{print $2}' | awk -F':' '{print $2}'| xargs)
 #        echo $buildstatus
         if [[ $buildstatus != "Finished" ]]
         then
             while IFS= read -r line || [ -n "$line" ]
             do
                  task_bld_num=$line
             done < "/app/integrate/${service}_hundered_build_number.txt"
             if [[ ${buildhealth} != "ABORTED" ]]
             then
                  output=$(curl -s "http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/AGILE/job/AirtelWork/job/$3/${task_bld_num}/consoleText" | grep "rollout to finish" | tail -n 1 | awk -F']' '{print $2}')
                  curl –v -s -X POST  https://api.telegram.org/bot$1/sendmessage -F chat_id=$2 -F text="$output"
             fi

         elif [ $buildstatus == "Finished" ]
         then
              curl –v -s -X POST  https://api.telegram.org/bot$1/sendmessage -F chat_id=$2 -F text="${service} 100% rollback execution finished with status ${buildhealth}"
#              echo "${service} rollback  execution completed"
              if [[ -f "/app/integrate/${service}_hundered_build_number.txt" ]]
              then
                   rm "/app/integrate/${service}_hundered_build_number.txt"
              fi

              if [[ -f "/app/integrate/${service}_hundered_rollback_new.txt" ]]
              then
                   rm "/app/integrate/${service}_hundered_rollback_new.text" 
              fi
              if [[ -f "/app/integrate/${service}_hundered_rollback.text" ]]
              then
                   rm "/app/integrate/${service}_hundered_rollback.text"
              fi
         fi
   fi 
done
