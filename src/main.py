import dearpygui.dearpygui as dpg
import time
import csv
from empty_csv_files import empty_csv_files
from data_window import win_one
from tasks_window import win_two

empty_csv_files()

dpg.create_context()
dpg.create_viewport(title='Timer Yes', width=390, height=604, resizable=False)

with dpg.font_registry():
    this_font = dpg.add_font("_internal/fonts/RobotoSerif-SemiBold.ttf", 15)

dpg.bind_font(this_font)

win_one()
win_two()

with dpg.theme() as borderless:
    with dpg.theme_component(dpg.mvWindowAppItem):
        dpg.add_theme_style(dpg.mvStyleVar_WindowBorderSize, 0, category=dpg.mvThemeCat_Core)

def timer_function(sender, app_data, user_data):
    start = time.time()
    started = True
    with open("time_air.csv", "w") as csvfile:
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow([start, started])

with dpg.window(tag="win_three", width=390, height=100, pos=(0, 304), no_title_bar=True, no_move=True, no_resize=True):
    dpg.add_separator(label="Управление таймером")
    dpg.add_button(label="Начать таймер", callback=timer_function)

with dpg.window(tag="win_four", width=390, height=200, pos=(0, 404), no_resize=True, no_title_bar=True, no_move=True):
    dpg.add_separator(label="Осталось времени")
    with dpg.group(horizontal=True):
        dpg.add_text("До конца сессии:")
        dpg.add_text(tag="session_timer")

dpg.setup_dearpygui()
dpg.show_viewport()

while dpg.is_dearpygui_running():
    with open("time_air.csv", "r") as foola:
        vline = next(csv.reader(foola))
        print(vline)

    if vline[0] != "Empty":
        with open("set_time.csv", "r") as csvfile:
            diffline = next(csv.reader(csvfile))
        set_to = float(diffline[0])

        now = time.time()
        to_pass = set_to - ((now - float(vline[0])) / 60)
        if to_pass < 0:
            dpg.set_value("session_timer", "Завершено")
        else:
            dpg.set_value("session_timer", to_pass)
    else:
        dpg.set_value("session_timer", "Сессия не была начата")

    dpg.render_dearpygui_frame()

dpg.start_dearpygui()
dpg.destroy_context()