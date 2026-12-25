import dearpygui.dearpygui as ddd
import csv
from time import sleep

time_to_assign = 0
tasks = []

def update_cur(sender, app_data, user_data):
    global time_to_assign, tasks
    print("app_data", app_data)
    for t in tasks:
        if user_data == t[0]:
            t[1] = app_data
    with open("task_table.csv", "w") as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerows(tasks)

    ddd.delete_item("win_two")
    win_two()

def win_two():
    global time_to_assign, tasks
    with ddd.window(tag="win_two", width=390, height=200, pos=(0, 104), no_title_bar=True, no_move=True, no_resize=True):

        with open("set_time.csv", "r") as csvfile:
            fst_line = next(csv.reader(csvfile))
        if fst_line[0] != "NONSENSE":
            time_to_assign = int(fst_line[0]) - int(fst_line[1])

        ddd.add_separator(label="Все задачи")

        tasks = []
        with open("task_table.csv", "r") as csvfile:
            csvr = csv.reader(csvfile)
            for line in csvr:
                if line[0] != "Название задачи":
                    tasks.append(line)
                    time_to_assign -= int(line[1])
                    print(time_to_assign)

        for t in tasks:
            task_name = t[0] + " - "
            with ddd.group(horizontal=True):
                ddd.add_text(task_name)
                ddd.add_text(t[1])