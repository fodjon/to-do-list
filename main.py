import display as d
import task_manager as tm
import json
from datetime import datetime as dt

file = "tasks.json"
try:
    tasks = tm.load_tasks()
except json.decoder.JSONDecodeError:
    with open(file, "w") as f:
        tasks = []
        json.dump(tasks, f)

while True:
    print("--- MENU PRINCIPAL ---")
    print(f"1.  ➕ Ajouter une tâche\n"
          f"2.  📋 Afficher toutes les tâches\n"
          f"3.  🔍 Rechercher une tâche\n"
          f"4.  ✏️  Modifier une tâche\n"
          f"5.  ✅ Marquer comme terminée\n"
          f"6.  🗑️  Supprimer une tâche\n"
          f"7.  📊 Statistiques\n"
          f"8.  🔧 Filtres et tri\n"
          f"9.  💾 Sauvegarder et quitter")
    choice = input("Choice : ")

    if choice == "1":
        tasks = tm.add_tasks(tasks)
        tm.save_tasks(tasks)
        input("Press any key to continue...")

    elif choice == "2":
        d.show_tasks(tasks)
        input("Press any key to continue...")

    elif choice == "3":
        tm.scearch_tasks(tasks)
        input("Press any key to continue...")

    elif choice == "4":
        tm.editing_task(tasks)
        tm.save_tasks(tasks)
        input("Press any key to continue...")

    elif choice == "5":
        tm.finish_task(tasks)
        tm.save_tasks(tasks)
        input("Press any key to continue...")

    elif choice == "6":
        tm.delete_task(tasks)
        tm.save_tasks(tasks)
        input("Press any key to continue...")

    elif choice == "7":
        tm.stat(tasks)
        input("Press any key to continue...")

    elif choice == "8":
        tm.filter_tasks(tasks)
        input("Press any key to continue...")

    elif choice == "9":
        tm.save_tasks(tasks)
        print("SAVED TASKS SUCCESSFULLY")
        break