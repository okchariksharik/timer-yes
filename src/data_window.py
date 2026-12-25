import dearpygui.dearpygui as dgg
import csv

from tasks_window import win_two

time_overall, amount_of_breaks, break_length = 0, 0, 0

time_to_assign, tasks = "Минут не введено", []

def save_info(sender, app_data, user_data):
    global time_overall, amount_of_breaks, break_length
    time_overall = dgg.get_value("time_overall")
    amount_of_breaks = 0
    break_length = dgg.get_value("break_length")

    with open("set_time.csv", "w") as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow([time_overall, amount_of_breaks, break_length])

    print(time_overall, amount_of_breaks, break_length)

    dgg.delete_item("time_form")
    dgg.delete_item("win_one")

    win_one()
    dgg.delete_item("win_two")
    win_two()

def close_time_form(sender, app_data, user_data):
    dgg.delete_item("time_form")

def time_form(sender, app_data, user_data):
    print(sender, user_data, app_data)
    with dgg.window(tag="time_form", width=360, height=213, pos=(0, 0), no_move=True, no_resize=True, no_collapse=True, on_close=close_time_form, label="Вводим данные о времени", modal=True):
        dgg.add_text("Общее время")
        dgg.add_input_text(tag="time_overall")
        #dgg.add_text("Время на перерывы")
        #dgg.add_input_text(tag="amount_of_breaks")
        dgg.add_button(label="Сохранить", callback=save_info)

def add_task(sender, app_data, user_data):
    writing_a = dgg.get_value("task_name")
    writing_b = dgg.get_value("alloted_for_task")
    li = []

    with open("task_table.csv", "r") as csvfile:
        csvreader = csv.reader(csvfile)
        for line in csvreader:
            li.append(line)
            print(line)
            print(li)

    with open("task_table.csv", "w", newline="") as csvfile:
            csvwriter = csv.writer(csvfile)
            for line in li:
                csvwriter.writerow(line)
            csvwriter.writerow([writing_a, writing_b])

    dgg.delete_item("task_form")
    dgg.delete_item("win_two")
    win_two()

def close_task_form(sender, app_data, user_data):
    dgg.delete_item("task_form")

def task_form():
    global time_to_assign, tasks
    with dgg.window(tag="task_form", width=310, height=193, pos=(0, 0), no_move=True, no_resize=True, no_collapse=True, on_close=close_task_form, label="Добавление новой задачи...", modal=True):
        dgg.add_text("Название")
        dgg.add_input_text(tag="task_name")

        with open("set_time.csv", "r") as csvfile:
            fst_line = next(csv.reader(csvfile))
        if fst_line[0] != "NONSENSE":
            time_to_assign = int(fst_line[0]) - int(fst_line[1])

        tasks = []
        with open("task_table.csv", "r") as csvfile:
            csvr = csv.reader(csvfile)
            for line in csvr:
                if line[0] != "Название задачи":
                    tasks.append(line)
                    time_to_assign -= int(line[1])
                    print(time_to_assign)

        text_to_dos = "Ocталось определить: " + str(time_to_assign)

        dgg.add_text("Определено времени (в минутах)")
        dgg.add_text(text_to_dos)
        dgg.add_input_text(tag="alloted_for_task")
        dgg.add_button(label="Добавить задачу", callback=add_task)

def win_one():
    with dgg.window(tag="win_one", width=390, height=104, pos=(0, 0), no_title_bar=True, no_move=True, no_resize=True):
        dgg.add_separator(label="Введите первые данные")
        dgg.add_button(label="Ввести данные о времени", callback=time_form)
        dgg.add_button(label="Добавить задачу", callback=task_form)