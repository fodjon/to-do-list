from datetime import datetime as dt

priority_list = ["h", "m", "l"]

def verif_priority(priority):
    while priority not in priority_list:
        priority = input("Priority (h/m/l): ").lower()
    if priority == "h":
        priority = "Hight priority"
    elif priority == "m":
        priority = "Medium priority"
    elif priority == "l":
        priority = "Low priority"
    return priority

def verif_date(date):
    while True:
        try:
            date = dt.strptime(date, "%d/%m/%y")
            date = date.strftime("%d-%m-%y")
            break
        except ValueError:
            date=input("Date format is dd/mm/yy : ")
    return date