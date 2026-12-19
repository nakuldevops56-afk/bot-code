



def task_build(update=Update, context=CallbackContext):
          query = update.callback_query

          if query.data == "yesselected":
               if stat_deployment is True:
                   j = 1
                   context.bot.send_message(configpa.configpa.chat_id,"We are proceeding")
                   task_build = requests.post("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/AGILE/job/AirtelWork/job/revisionRollbackbeta/buildWithParameters?PROJECT=airw&ROLLBACK_TO=100&SERVICE=task-manager-service&REVERT_VERSION=v9.2.57")
                   time.sleep(8)
                   task_build_number = requests.get("http://b0223562:1125b19fcb2d417932379e4871487937c9@jenkins-service.airtelworld.in:8080/job/AGILE/job/AirtelWork/job/revisionRollbackbeta/lastBuild/buildNumber")
                   task_build_number = task_build_number.text

                   #while True:
                   with open("task_build_number.txt",'w') as f:
                              f.write(task_build_number)
                   while j != 0:
                        print("inside while")
                        os.system('sh rollbacktaskstatus.sh')
                        #context.bot.send_message(configpa.configpa.chat_id, j)
                        time.sleep(20)
                        j = j+1
                        build_status = os.system('sh build_status.sh')
                        task_build_status = build_status
                        if task_build_status == "Finished":
                              print("inside if")
                              j = 0
                              context.bot.send_message(configpa.configpa.chat_id, "Job Execution Completed")

                              #       break
          if query.data == "noselected":
            context.bot.send_message(configpa.configpa.chat_id, "we are not proceeding")

