import csv

def empty_csv_files():
    with open("task_table.csv", "w") as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(["Название задачи", 'Отведено на задачу (в минутах)'])

    with open("tab.csv", "w") as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(["Всего отведено (в минутах)", "Отведено на перерывы (в минутах)"])

    with open("time_air.csv", "w") as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(["Empty"])

    with open("set_time.csv", "w") as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(["Empty"])

    with open("breaks.csv", "w") as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow([0, 0])