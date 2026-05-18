import json
from datetime import datetime as dt
import validation as v
import display as d

file="tasks.json"
def load_tasks():
    with open(file, "r") as f:
        tasks = json.load(f)
        return tasks

def add_tasks(tasks):
    task = {"id" : len(tasks)+1}

    title = input("Title : ")
    description = input("Description : ")
    priority = input("Priority (h/m/l): ").lower()
    priority = v.verif_priority(priority)
    date = input("Date (dd/mm/yy) : ")
    date = v.verif_date(date)
    type_of_task = input("Type of task : ")

    task["title"] = title
    task["description"] = description
    task["priority"] = priority
    task["date"] = date
    task["type"] = type_of_task
    task["status"] = "To do"
    tasks.append(task)

    return tasks

def save_tasks(tasks):
    with open(file, "w") as f:
        json.dump(tasks, f)

def scearch_tasks(tasks):
    scearching_tasks = input("Scearching tasks : ")
    result = []
    for tk in tasks:
        if scearching_tasks in tk.values():
            result.append(tk)
    if len(result) == 0:
        print("No tasks founds")
    else:
        for tk in result:
            print(
                f'{d.priority_emoji(tk)} [{tk["id"]}] {tk["title"]} ({tk["priority"]})\n   📝 {tk["description"]}\n   '
                f'📅 Echéance : {tk["date"]}\n   📂 Category : {tk["type"]} \n   {d.status_emoji(tk)} Status : {tk["status"]} ')

def editing_task(tasks):
    d.show_tasks(tasks)
    while True:
        try:
            id_task = int(input("Task ID you want to finish : "))
            if 1 <= id_task <= len(tasks):  # ✅ Vérifier la plage
                break
            else:
                print("❌ Invalid task ID")
        except ValueError:
            print("❌ Please enter a number")
    task_to_edit = tasks[id_task - 1]
    print("What do you want to edit?")
    choice = input(f"Title(1) \n"
          f"Description(2) \n"
          f"Priority(3) \n"
          f"Limited date(4) \n"
          f"Type of task(5) \n"
          f"Choice : ")
    if choice == "1":
        new_title = input("New Title: ")
        task_to_edit["title"] = new_title

    elif choice == "2":
        new_description = input("New Description: ")
        task_to_edit["description"] = new_description

    elif choice == "3":
        priority = input("New priority: ")
        task_to_edit["priority"] = v.verif_priority(priority)

    elif choice == "4":
        date = input("New Limited date: ")
        task_to_edit["date"] = v.verif_date(date)

    elif choice == "5":
        type_of_task = input("New type of task: ")
        task_to_edit["type"] = type_of_task
    tasks[id_task-1] = task_to_edit

def finish_task(tasks):
    d.show_tasks(tasks)
    while True:
        try:
            id_task = int(input("Task ID you want to finish : "))
            if 1 <= id_task <= len(tasks):
                break
            else:
                print("❌ Invalid task ID")
        except ValueError:
            print("❌ Please enter a number")
    task_to_finish = tasks[id_task-1]
    task_to_finish["status"] = "Done"
    tasks[id_task-1] = task_to_finish
    print(f"Task [{id_task}] has been finished")

def delete_task(tasks):
    d.show_tasks(tasks)
    id_task = int(input("Task ID you want to delete : "))
    del tasks[id_task - 1]
    for tk in tasks:
        if tk["id"] > id_task:
            tk["id"] -=1
            tasks[tk["id"]-1] = tk
    print(f"Task [{id_task}] has been deleted")

def stat(tasks):
    nb_finish_tasks = 0
    nb_to_do_tasks = 0
    nb_h_tasks = 0
    nb_m_tasks = 0
    nb_l_tasks = 0
    nb_late_tasks = 0

    for tk in tasks:
        if tk["status"] == "To do":
            nb_to_do_tasks += 1
        else:
            nb_finish_tasks += 1
        if tk["priority"] == "Hight priority":
            nb_h_tasks += 1
        elif tk["priority"] == "Medium priority":
            nb_m_tasks += 1
        elif tk["priority"] == "Low priority":
            nb_l_tasks += 1
        if tk["date"] < dt.now().strftime("%d-%m-%y"):
            nb_late_tasks += 1


    print(f"==========================================\n"
          f"📊 STATISTIQUES\n"
          f"==========================================")

    print(f"📈Global \n"
          f"   Total of tasks : {len(tasks)}\n"
          f"   Finished tasks : {nb_finish_tasks} ({nb_finish_tasks/len(tasks)*100}%)\n"
          f"   unfinished tasks : {nb_to_do_tasks} ({nb_to_do_tasks/len(tasks)*100}%)")

    print(f"🎯 PRIORITÉS\n"
          f"   Hight priority : {nb_h_tasks} ({nb_h_tasks/len(tasks)*100}%)\n"
          f"   Medium priority : {nb_m_tasks} ({nb_m_tasks/len(tasks)*100})\n"
          f"   Low priority : {nb_l_tasks} ({nb_l_tasks/len(tasks)*100})\n")

    print(f"⏰ ÉCHÉANCES\n"
          f"Late : {nb_late_tasks}\n")

def filter_tasks(tasks):
    to_do_list = []
    done_list = []
    h_list = []
    m_list = []
    l_list = []
    print("\n--- FILTRES ET TRI ---")
    print("1. Afficher par statut (To do / Done)")
    print("2. Afficher par priorité")
    choice = input("Votre choix : ")

    if choice == "1":
        for tk in tasks:
            if tk["status"] == "To do":
                to_do_list.append(tk)
            elif tk["status"] == "Done":
                done_list.append(tk)
        done_list = done_list + to_do_list
        d.show_tasks(done_list)
    elif choice == "2":
        for tk in tasks:
            if tk["priority"] == "Hight priority":
                h_list.append(tk)
            elif tk["priority"] == "Medium priority":
                m_list.append(tk)
            elif tk["priority"] == "Low priority":
                l_list.append(tk)
        h_list = h_list + m_list + l_list
        d.show_tasks(h_list)