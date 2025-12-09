import tkinter as tk
from tkinter import ttk
import time
import math

class TimerStopwatchApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Таймер и Секундомер")
        self.root.geometry("500x700")
        self.root.resizable(True, True)
        self.root.configure(bg="#1a1a2e")
        
        # Переменные для секундомера
        self.stopwatch_running = False
        self.stopwatch_start_time = 0
        self.stopwatch_elapsed = 0
        
        # Переменные для таймера
        self.timer_running = False
        self.timer_remaining = 0
        self.timer_total = 0
        
        # Создание вкладок
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Стилизация вкладок
        style = ttk.Style()
        style.theme_use('default')
        style.configure('TNotebook', background="#1a1a2e", borderwidth=0)
        style.configure('TNotebook.Tab', background="#16213e", foreground="white", 
                       padding=[20, 10], font=('Arial', 11, 'bold'))
        style.map('TNotebook.Tab', background=[('selected', '#0f3460')])
        
        # Создание фреймов для вкладок
        self.stopwatch_frame = tk.Frame(self.notebook, bg="#1a1a2e")
        self.timer_frame = tk.Frame(self.notebook, bg="#1a1a2e")
        
        self.notebook.add(self.stopwatch_frame, text="⏱ Секундомер")
        self.notebook.add(self.timer_frame, text="⏲ Таймер")
        
        self.create_stopwatch_ui()
        self.create_timer_ui()
        
    def create_stopwatch_ui(self):
        # Canvas для анимации
        self.sw_canvas = tk.Canvas(self.stopwatch_frame, width=300, height=300, 
                                   bg="#1a1a2e", highlightthickness=0)
        self.sw_canvas.pack(pady=20)
        
        # Рисование круга
        self.sw_circle = self.sw_canvas.create_oval(50, 50, 250, 250, 
                                                    outline="#0f3460", width=8)
        self.sw_arc = self.sw_canvas.create_arc(50, 50, 250, 250, 
                                               start=90, extent=0, 
                                               outline="#e94560", width=8, style="arc")
        
        # Метки времени
        self.sw_time_label = tk.Label(self.stopwatch_frame, text="00:00:00", 
                                      font=("Arial", 48, "bold"), 
                                      fg="#e94560", bg="#1a1a2e")
        self.sw_time_label.pack(pady=20)
        
        self.sw_ms_label = tk.Label(self.stopwatch_frame, text=".00", 
                                    font=("Arial", 24), 
                                    fg="#ffffff", bg="#1a1a2e")
        self.sw_ms_label.pack()
        
        # Кнопки управления
        button_frame = tk.Frame(self.stopwatch_frame, bg="#1a1a2e")
        button_frame.pack(pady=30)
        
        self.sw_start_btn = tk.Button(button_frame, text="Старт", 
                                      command=self.start_stopwatch,
                                      font=("Arial", 14, "bold"),
                                      bg="#0f3460", fg="white",
                                      width=10, height=2,
                                      relief="flat", cursor="hand2")
        self.sw_start_btn.pack(side="left", padx=10)
        
        self.sw_reset_btn = tk.Button(button_frame, text="Сброс", 
                                      command=self.reset_stopwatch,
                                      font=("Arial", 14, "bold"),
                                      bg="#16213e", fg="white",
                                      width=10, height=2,
                                      relief="flat", cursor="hand2")
        self.sw_reset_btn.pack(side="left", padx=10)
        
    def create_timer_ui(self):
        # Canvas для анимации
        self.timer_canvas = tk.Canvas(self.timer_frame, width=300, height=300, 
                                      bg="#1a1a2e", highlightthickness=0)
        self.timer_canvas.pack(pady=20)
        
        # Рисование круга
        self.timer_circle = self.timer_canvas.create_oval(50, 50, 250, 250, 
                                                          outline="#0f3460", width=8)
        self.timer_arc = self.timer_canvas.create_arc(50, 50, 250, 250, 
                                                      start=90, extent=0, 
                                                      outline="#e94560", width=8, style="arc")
        
        # Метка времени
        self.timer_time_label = tk.Label(self.timer_frame, text="00:00:00", 
                                         font=("Arial", 48, "bold"), 
                                         fg="#e94560", bg="#1a1a2e")
        self.timer_time_label.pack(pady=20)
        
        # Поля ввода времени
        input_frame = tk.Frame(self.timer_frame, bg="#1a1a2e")
        input_frame.pack(pady=20)
        
        tk.Label(input_frame, text="Часы:", font=("Arial", 12), 
                fg="white", bg="#1a1a2e").grid(row=0, column=0, padx=5)
        self.hours_entry = tk.Entry(input_frame, width=5, font=("Arial", 14),
                                    justify="center", bg="#16213e", fg="white",
                                    insertbackground="white")
        self.hours_entry.insert(0, "0")
        self.hours_entry.grid(row=1, column=0, padx=5)
        
        tk.Label(input_frame, text="Минуты:", font=("Arial", 12), 
                fg="white", bg="#1a1a2e").grid(row=0, column=1, padx=5)
        self.minutes_entry = tk.Entry(input_frame, width=5, font=("Arial", 14),
                                      justify="center", bg="#16213e", fg="white",
                                      insertbackground="white")
        self.minutes_entry.insert(0, "0")
        self.minutes_entry.grid(row=1, column=1, padx=5)
        
        tk.Label(input_frame, text="Секунды:", font=("Arial", 12), 
                fg="white", bg="#1a1a2e").grid(row=0, column=2, padx=5)
        self.seconds_entry = tk.Entry(input_frame, width=5, font=("Arial", 14),
                                      justify="center", bg="#16213e", fg="white",
                                      insertbackground="white")
        self.seconds_entry.insert(0, "0")
        self.seconds_entry.grid(row=1, column=2, padx=5)
        
        # Кнопки управления
        button_frame = tk.Frame(self.timer_frame, bg="#1a1a2e")
        button_frame.pack(pady=20)
        
        self.timer_start_btn = tk.Button(button_frame, text="Старт", 
                                        command=self.start_timer,
                                        font=("Arial", 14, "bold"),
                                        bg="#0f3460", fg="white",
                                        width=10, height=2,
                                        relief="flat", cursor="hand2")
        self.timer_start_btn.pack(side="left", padx=10)
        
        self.timer_reset_btn = tk.Button(button_frame, text="Сброс", 
                                        command=self.reset_timer,
                                        font=("Arial", 14, "bold"),
                                        bg="#16213e", fg="white",
                                        width=10, height=2,
                                        relief="flat", cursor="hand2")
        self.timer_reset_btn.pack(side="left", padx=10)
        
    def start_stopwatch(self):
        if not self.stopwatch_running:
            self.stopwatch_running = True
            self.stopwatch_start_time = time.time() - self.stopwatch_elapsed
            self.sw_start_btn.config(text="Стоп", bg="#e94560")
            self.update_stopwatch()
        else:
            self.stopwatch_running = False
            self.sw_start_btn.config(text="Продолжить", bg="#0f3460")
            
    def reset_stopwatch(self):
        self.stopwatch_running = False
        self.stopwatch_elapsed = 0
        self.sw_start_btn.config(text="Старт", bg="#0f3460")
        self.sw_time_label.config(text="00:00:00")
        self.sw_ms_label.config(text=".00")
        self.sw_canvas.itemconfig(self.sw_arc, extent=0)
        
    def update_stopwatch(self):
        if self.stopwatch_running:
            self.stopwatch_elapsed = time.time() - self.stopwatch_start_time
            
            hours = int(self.stopwatch_elapsed // 3600)
            minutes = int((self.stopwatch_elapsed % 3600) // 60)
            seconds = int(self.stopwatch_elapsed % 60)
            milliseconds = int((self.stopwatch_elapsed % 1) * 100)
            
            time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
            ms_str = f".{milliseconds:02d}"
            
            self.sw_time_label.config(text=time_str)
            self.sw_ms_label.config(text=ms_str)
            
            # Анимация круга (полный оборот каждую минуту)
            angle = (self.stopwatch_elapsed % 60) * 6
            self.sw_canvas.itemconfig(self.sw_arc, extent=-angle)
            
            self.root.after(10, self.update_stopwatch)
            
    def start_timer(self):
        if not self.timer_running:
            if self.timer_remaining == 0:
                try:
                    hours = int(self.hours_entry.get())
                    minutes = int(self.minutes_entry.get())
                    seconds = int(self.seconds_entry.get())
                    self.timer_remaining = hours * 3600 + minutes * 60 + seconds
                    self.timer_total = self.timer_remaining
                    
                    if self.timer_remaining <= 0:
                        return
                except ValueError:
                    return
                    
            self.timer_running = True
            self.timer_start_btn.config(text="Пауза", bg="#e94560")
            self.update_timer()
        else:
            self.timer_running = False
            self.timer_start_btn.config(text="Продолжить", bg="#0f3460")
            
    def reset_timer(self):
        self.timer_running = False
        self.timer_remaining = 0
        self.timer_total = 0
        self.timer_start_btn.config(text="Старт", bg="#0f3460")
        self.timer_time_label.config(text="00:00:00", fg="#e94560")
        self.timer_canvas.itemconfig(self.timer_arc, extent=0)
        
    def update_timer(self):
        if self.timer_running and self.timer_remaining > 0:
            self.timer_remaining -= 1
            
            hours = self.timer_remaining // 3600
            minutes = (self.timer_remaining % 3600) // 60
            seconds = self.timer_remaining % 60
            
            time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
            self.timer_time_label.config(text=time_str)
            
            # Анимация круга
            if self.timer_total > 0:
                progress = (self.timer_total - self.timer_remaining) / self.timer_total
                angle = progress * 360
                self.timer_canvas.itemconfig(self.timer_arc, extent=-angle)
            
            # Изменение цвета при малом времени
            if self.timer_remaining <= 10:
                self.timer_time_label.config(fg="#ff6b6b")
            
            self.root.after(1000, self.update_timer)
        elif self.timer_remaining == 0 and self.timer_running:
            self.timer_running = False
            self.timer_start_btn.config(text="Старт", bg="#0f3460")
            self.timer_time_label.config(text="ВРЕМЯ!", fg="#00ff00")
            self.root.bell()

if __name__ == "__main__":
    root = tk.Tk()
    app = TimerStopwatchApp(root)
    root.mainloop()