import tkinter as tk
from tkinter import messagebox, ttk
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import math
import datetime


class RaidCounterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Rust Raid Calculator")
        self.root.geometry("1980x1024")

        # Данные для расчета (HP объектов и урон взрывчатки)
        self.hp_data = {
            "ru": {
                "Каменная стена": 500,
                "Металлическая стена": 1000,
                "Бронированная стена": 2000,
                "Деревянная стена": 250,
                "Каменная дверь": 500,
                "Металлическая дверь": 800,
                "Бронированная дверь": 1000,
                "Деревянная дверь": 200
            },
            "en": {
                "Stone Wall": 500,
                "Metal Wall": 1000,
                "Armored Wall": 2000,
                "Wooden Wall": 250,
                "Stone Door": 500,
                "Metal Door": 800,
                "Armored Door": 1000,
                "Wooden Door": 200
            },
            "it": {
                "Muro di pietra": 500,
                "Muro di metallo": 1000,
                "Muro blindato": 2000,
                "Muro di legno": 250,
                "Porta di pietra": 500,
                "Porta di metallo": 800,
                "Porta blindata": 1000,
                "Porta di legno": 200
            }
        }

        self.explosive_data = {
            "ru": {
                "Ракета": 325,
                "C4": 550,
                "Satchel Charge": 75,
                "Beancan Grenade": 25
            },
            "en": {
                "Rocket": 325,
                "C4": 550,
                "Satchel Charge": 75,
                "Beancan Grenade": 25
            },
            "it": {
                "Razzo": 325,
                "C4": 550,
                "Carica esplosiva": 75,
                "Granata Beancan": 25
            }
        }

        # Тексты для локализации
        self.texts = {
            "ru": {
                "title": "🛠 Калькулятор рейдов Rust 🧨",
                "calc_frame": "💣 Расчет взрывчатки",
                "object_label": "Тип объекта:",
                "count_label": "Количество:",
                "explosive_label": "Тип взрывчатки:",
                "calc_button": "🔍 Рассчитать",
                "raid_frame": "📜 Учет рейдов",
                "raid_label": "Описание рейда:",
                "add_button": "➕ Добавить рейд",
                "stats_button": "📊 Статистика",
                "reset_button": "🗑 Сброс",
                "error_count": "Введите корректное число объектов!",
                "error_positive": "Введите положительное количество объектов!",
                "error_raid": "Введите описание рейда!",
                "success_raid": "Рейд '{}' добавлен!",
                "success_reset": "Все данные сброшены!",
                "confirm_reset": "Вы уверены, что хотите сбросить все данные?",
                "no_raids": "Рейдов пока нет.",
                "total_raids": "Всего рейдов: {}",
                "raid_list": "Список рейдов:",
                "output_object": "Объект: {}",
                "output_count": "Количество: {}",
                "output_explosive": "Взрывчатка: {}",
                "output_needed": "Необходимо: {} {}",
                "reset_output": "Данные сброшены."
            },
            "en": {
                "title": "🛠 Rust Raid Calculator 🧨",
                "calc_frame": "💣 Explosives Calculator",
                "object_label": "Object Type:",
                "count_label": "Quantity:",
                "explosive_label": "Explosive Type:",
                "calc_button": "🔍 Calculate",
                "raid_frame": "📜 Raid Tracker",
                "raid_label": "Raid Description:",
                "add_button": "➕ Add Raid",
                "stats_button": "📊 Statistics",
                "reset_button": "🗑 Reset",
                "error_count": "Enter a valid number of objects!",
                "error_positive": "Enter a positive number of objects!",
                "error_raid": "Enter a raid description!",
                "success_raid": "Raid '{}' added!",
                "success_reset": "All data reset!",
                "confirm_reset": "Are you sure you want to reset all data?",
                "no_raids": "No raids yet.",
                "total_raids": "Total raids: {}",
                "raid_list": "Raid list:",
                "output_object": "Object: {}",
                "output_count": "Quantity: {}",
                "output_explosive": "Explosive: {}",
                "output_needed": "Needed: {} {}",
                "reset_output": "Data reset."
            },
            "it": {
                "title": "🛠 Calcolatore di Raid Rust 🧨",
                "calc_frame": "💣 Calcolatore di esplosivi",
                "object_label": "Tipo di oggetto:",
                "count_label": "Quantità:",
                "explosive_label": "Tipo di esplosivo:",
                "calc_button": "🔍 Calcola",
                "raid_frame": "📜 Registro dei raid",
                "raid_label": "Descrizione del raid:",
                "add_button": "➕ Aggiungi raid",
                "stats_button": "📊 Statistiche",
                "reset_button": "🗑 Resetta",
                "error_count": "Inserisci un numero valido di oggetti!",
                "error_positive": "Inserisci un numero positivo di oggetti!",
                "error_raid": "Inserisci una descrizione del raid!",
                "success_raid": "Raid '{}' aggiunto!",
                "success_reset": "Tutti i dati sono stati resettati!",
                "confirm_reset": "Sei sicuro di voler resettare tutti i dati?",
                "no_raids": "Nessun raid ancora.",
                "total_raids": "Totale raid: {}",
                "raid_list": "Elenco dei raid:",
                "output_object": "Oggetto: {}",
                "output_count": "Quantità: {}",
                "output_explosive": "Esplosivo: {}",
                "output_needed": "Necessario: {} {}",
                "reset_output": "Dati resettati."
            }
        }

        # Список для хранения рейдов
        self.raids = []

        # Показать лобби для выбора языка
        self.show_language_lobby()

    def show_language_lobby(self):
        # Очистка окна
        for widget in self.root.winfo_children():
            widget.destroy()

        # Контейнер для лобби
        lobby_frame = ttk.Frame(self.root, padding=20, bootstyle="dark")
        lobby_frame.pack(fill=BOTH, expand=True)

        # Заголовок
        ttk.Label(lobby_frame, text="🌐 Выберите язык / Choose Language / Scegli Lingua", font=("Arial", 16, "bold"),
                  bootstyle="inverse-dark").pack(pady=20)

        # Кнопки выбора языка
        ttk.Button(lobby_frame, text="Русский", command=lambda: self.start_app("ru"), bootstyle="primary-outline",
                   style="TButton").pack(pady=10)
        ttk.Button(lobby_frame, text="English", command=lambda: self.start_app("en"), bootstyle="primary-outline",
                   style="TButton").pack(pady=10)
        ttk.Button(lobby_frame, text="Italiano", command=lambda: self.start_app("it"), bootstyle="primary-outline",
                   style="TButton").pack(pady=10)

    def start_app(self, lang):
        self.lang = lang
        self.root.geometry("600x700")
        self.create_widgets()

    def create_widgets(self):
        # Очистка окна
        for widget in self.root.winfo_children():
            widget.destroy()

        # Стиль
        style = ttk.Style()
        style.configure("TButton", font=("Arial", 12, "bold"))
        style.configure("TLabel", font=("Arial", 12))
        style.configure("Title.TLabel", font=("Arial", 18, "bold"))
        style.configure("TCombobox", font=("Arial", 11))

        # Главный контейнер
        main_frame = ttk.Frame(self.root, padding=10, bootstyle="dark")
        main_frame.pack(fill=BOTH, expand=True)

        # Заголовок
        title_label = ttk.Label(main_frame, text=self.texts[self.lang]["title"], bootstyle="inverse-dark",
                                style="Title.TLabel")
        title_label.pack(pady=15)

        # Секция расчета взрывчатки
        calc_frame = ttk.LabelFrame(main_frame, text=self.texts[self.lang]["calc_frame"], padding=10,
                                    bootstyle="warning")
        calc_frame.pack(fill=X, padx=10, pady=5)

        # Выбор объекта
        ttk.Label(calc_frame, text=self.texts[self.lang]["object_label"], bootstyle="light").pack(anchor=W, pady=5)
        self.object_var = tk.StringVar()
        object_menu = ttk.Combobox(calc_frame, textvariable=self.object_var,
                                   values=list(self.hp_data[self.lang].keys()), state="readonly", bootstyle="secondary")
        object_menu.pack(fill=X, pady=5)
        object_menu.set(list(self.hp_data[self.lang].keys())[0])

        # Количество объектов
        ttk.Label(calc_frame, text=self.texts[self.lang]["count_label"], bootstyle="light").pack(anchor=W, pady=5)
        self.entry_count = ttk.Entry(calc_frame, width=10, bootstyle="secondary")
        self.entry_count.pack(fill=X, pady=5)

        # Выбор взрывчатки
        ttk.Label(calc_frame, text=self.texts[self.lang]["explosive_label"], bootstyle="light").pack(anchor=W, pady=5)
        self.explosive_var = tk.StringVar()
        explosive_menu = ttk.Combobox(calc_frame, textvariable=self.explosive_var,
                                      values=list(self.explosive_data[self.lang].keys()), state="readonly",
                                      bootstyle="secondary")
        explosive_menu.pack(fill=X, pady=5)
        explosive_menu.set(list(self.explosive_data[self.lang].keys())[0])

        # Кнопка расчета
        calc_button = ttk.Button(calc_frame, text=self.texts[self.lang]["calc_button"],
                                 command=self.calculate_explosives, bootstyle="warning-outline", style="TButton")
        calc_button.pack(pady=10)

        # Секция добавления рейда
        raid_frame = ttk.LabelFrame(main_frame, text=self.texts[self.lang]["raid_frame"], padding=10,
                                    bootstyle="warning")
        raid_frame.pack(fill=X, padx=10, pady=5)

        ttk.Label(raid_frame, text=self.texts[self.lang]["raid_label"], bootstyle="light").pack(anchor=W, pady=5)
        self.entry_raid = ttk.Entry(raid_frame, bootstyle="secondary")
        self.entry_raid.pack(fill=X, pady=5)

        add_button = ttk.Button(raid_frame, text=self.texts[self.lang]["add_button"], command=self.add_raid,
                                bootstyle="success-outline", style="TButton")
        add_button.pack(pady=10)

        # Кнопки управления
        control_frame = ttk.Frame(main_frame)
        control_frame.pack(fill=X, padx=10, pady=5)

        stats_button = ttk.Button(control_frame, text=self.texts[self.lang]["stats_button"], command=self.show_stats,
                                  bootstyle="info-outline", style="TButton")
        stats_button.pack(side=LEFT, padx=5)

        reset_button = ttk.Button(control_frame, text=self.texts[self.lang]["reset_button"], command=self.reset_data,
                                  bootstyle="danger-outline", style="TButton")
        reset_button.pack(side=LEFT, padx=5)

        # Текстовое поле для вывода
        self.text_output = tk.Text(main_frame, height=12, font=("Arial", 11), bg="#2e2e2e", fg="white",
                                   insertbackground="white")
        self.text_output.pack(fill=BOTH, padx=10, pady=10, expand=True)

    def calculate_explosives(self):
        try:
            count = int(self.entry_count.get().strip())
            if count <= 0:
                messagebox.showwarning("Ошибка", self.texts[self.lang]["error_positive"])
                return
        except ValueError:
            messagebox.showwarning("Ошибка", self.texts[self.lang]["error_count"])
            return

        object_type = self.object_var.get()
        explosive_type = self.explosive_var.get()

        hp = self.hp_data[self.lang][object_type]
        damage = self.explosive_data[self.lang][explosive_type]
        explosives_needed = math.ceil(hp / damage) * count

        self.text_output.delete(1.0, tk.END)
        self.text_output.insert(tk.END, self.texts[self.lang]["output_object"].format(object_type) + "\n")
        self.text_output.insert(tk.END, self.texts[self.lang]["output_count"].format(count) + "\n")
        self.text_output.insert(tk.END, self.texts[self.lang]["output_explosive"].format(explosive_type) + "\n")
        self.text_output.insert(tk.END,
                                self.texts[self.lang]["output_needed"].format(explosives_needed, explosive_type) + "\n")

    def add_raid(self):
        raid_description = self.entry_raid.get().strip()
        if not raid_description:
            messagebox.showwarning("Ошибка", self.texts[self.lang]["error_raid"])
            return

        raid_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.raids.append({"description": raid_description, "time": raid_time})
        self.entry_raid.delete(0, tk.END)
        messagebox.showinfo("Успех", self.texts[self.lang]["success_raid"].format(raid_description))

    def show_stats(self):
        self.text_output.delete(1.0, tk.END)
        if not self.raids:
            self.text_output.insert(tk.END, self.texts[self.lang]["no_raids"] + "\n")
            return

        total_raids = len(self.raids)
        self.text_output.insert(tk.END, self.texts[self.lang]["total_raids"].format(total_raids) + "\n\n")
        self.text_output.insert(tk.END, self.texts[self.lang]["raid_list"] + "\n")

        for i, raid in enumerate(self.raids, 1):
            self.text_output.insert(tk.END, f"{i}. {raid['description']} ({raid['time']})\n")

    def reset_data(self):
        if messagebox.askyesno("Подтверждение", self.texts[self.lang]["confirm_reset"]):
            self.raids = []
            self.text_output.delete(1.0, tk.END)
            self.text_output.insert(tk.END, self.texts[self.lang]["reset_output"] + "\n")
            self.entry_count.delete(0, tk.END)
            self.entry_raid.delete(0, tk.END)
            messagebox.showinfo("Успех", self.texts[self.lang]["success_reset"])


if __name__ == "__main__":
    root = ttk.Window(themename="darkly")
    app = RaidCounterApp(root)
    root.mainloop()