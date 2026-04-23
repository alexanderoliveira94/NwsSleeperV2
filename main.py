# -*- coding: utf-8 -*-
import customtkinter as ctk
import threading
import time
import os
import sys

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


class SleepTimerApp:

    def __init__(self, root):
        self.root = root
        self.root.title("NWS Timer")
        self.root.geometry("400x400")

        # ÍCONE (COM PROTEÇÃO)
        try:
            self.root.iconbitmap(resource_path("icon3.ico"))
        except:
            pass

        self.running = False
        self.remaining_time = 0
        self.warning_shown = False

        # HORAS
        self.label_h = ctk.CTkLabel(root, text="Horas:")
        self.label_h.pack(pady=(10, 0))

        self.combo_h = ctk.CTkComboBox(
            root,
            values=[str(i) for i in range(6)]
        )
        self.combo_h.set("0")
        self.combo_h.pack(pady=5)

        # MINUTOS
        self.label_m = ctk.CTkLabel(root, text="Minutos:")
        self.label_m.pack(pady=(10, 0))

        self.combo_m = ctk.CTkComboBox(
            root,
            values=["0", "15", "30", "45"]
        )
        self.combo_m.set("0")
        self.combo_m.pack(pady=5)

        # TIMER
        self.timer_label = ctk.CTkLabel(root, text="00:00:00", font=("Arial", 30))
        self.timer_label.pack(pady=20)

        # BOTÕES
        self.start_btn = ctk.CTkButton(root, text="Iniciar", command=self.start_timer)
        self.start_btn.pack(pady=5)

        self.cancel_btn = ctk.CTkButton(root, text="Cancelar", command=self.cancel_timer)
        self.cancel_btn.pack(pady=5)

        self.clear_btn = ctk.CTkButton(root, text="Limpar", command=self.clear_fields)
        self.clear_btn.pack(pady=5)

    def start_timer(self):
        if self.running:
            return

        try:
            horas = int(self.combo_h.get())
            minutos = int(self.combo_m.get())

            self.remaining_time = (horas * 3600) + (minutos * 60)

            if self.remaining_time <= 0:
                raise ValueError

        except:
            self.show_error("Selecione valores válidos!")
            return

        self.running = True
        self.warning_shown = False

        threading.Thread(target=self.run_timer, daemon=True).start()

    def run_timer(self):
        while self.remaining_time > 0 and self.running:
            horas = self.remaining_time // 3600
            minutos = (self.remaining_time % 3600) // 60
            segundos = self.remaining_time % 60

            self.root.after(0, self.update_timer_label, horas, minutos, segundos)

            # ALERTA 5 MIN
            if self.remaining_time <= 300 and not self.warning_shown:
                self.warning_shown = True
                self.root.after(0, self.show_warning)

            time.sleep(1)
            self.remaining_time -= 1

        if self.running:
            self.shutdown()

    def update_timer_label(self, h, m, s):
        self.timer_label.configure(text=f"{h:02}:{m:02}:{s:02}")

    def cancel_timer(self):
        self.running = False
        self.remaining_time = 0
        self.timer_label.configure(text="00:00:00")

    def clear_fields(self):
        self.running = False
        self.remaining_time = 0
        self.warning_shown = False

        self.combo_h.set("0")
        self.combo_m.set("0")

        self.timer_label.configure(text="00:00:00")

    def show_warning(self):
        warning = ctk.CTkToplevel(self.root)
        warning.title("Atenção")
        warning.geometry("300x150")

        label = ctk.CTkLabel(
            warning,
            text="O computador vai desligar em até 5 minutos!"
        )
        label.pack(pady=20)

        btn = ctk.CTkButton(warning, text="OK", command=warning.destroy)
        btn.pack(pady=10)

    def show_error(self, message):
        error = ctk.CTkToplevel(self.root)
        error.title("Erro")
        error.geometry("300x150")

        label = ctk.CTkLabel(error, text=message)
        label.pack(pady=20)

        btn = ctk.CTkButton(error, text="OK", command=error.destroy)
        btn.pack(pady=10)

    def shutdown(self):
        # ⚠️ cuidado ao testar
        os.system("shutdown /s /t 1")


if __name__ == "__main__":
    root = ctk.CTk()
    app = SleepTimerApp(root)
    root.mainloop()