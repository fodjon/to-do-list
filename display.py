file = "tasks.json"
def priority_emoji(task):
    if task["priority"] == "Hight priority":
        priority_str = "🔴"
    elif task["priority"] == "Medium priority":
        priority_str = "🟡"
    elif task["priority"] == "Low priority":
        priority_str = "🟢"
    return priority_str

def status_emoji(task):
    if task["status"] == "To do":
        status_str = "🔄"
    else:
        status_str = "✅"
    return status_str

def show_tasks(tasks):
    print("---Task List---")
    if len(tasks) == 0:
        print("No tasks")
    else:
        for tk in tasks:
            print(f'{priority_emoji(tk)} [{tk["id"]}] {tk["title"]} ({tk["priority"]})\n   📝 {tk["description"]}\n   '
                  f'📅 Echéance : {tk["date"]}\n   📂 Category : {tk["type"]} \n   {status_emoji(tk)} Status : {tk["status"]} ')

def show_task(tk):
    print(f'{priority_emoji(tk)} [{tk["id"]}] {tk["title"]} ({tk["priority"]})\n   📝 {tk["description"]}\n   '
          f'📅 Echéance : {tk["date"]}\n   📂 Category : {tk["type"]} \n   {status_emoji(tk)} Status : {tk["status"]} ')