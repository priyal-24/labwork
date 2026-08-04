from datetime import datetime
def days_between(date1,date2):
    d1 = datetime.strptime(date1, "%d-%m-%Y")
    d2 = datetime.strptime(date1, "%d-%m-%Y")

    return abs((d2 - d1).days)