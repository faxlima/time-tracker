import tkinter as tk
from tkinter import messagebox
import csv
from datetime import datetime
import os

DATA_FILE = f'data/[{datetime.now().strftime('%Y%m%d')}]timetracker.csv'

def register_event(tag):
    now = datetime.now().strftime('%Y-%m-%dT%H:%M:%S')
    data = f'[{now}]{tag}'

    try:
        with open(DATA_FILE, mode='a+', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([now, tag])
            # Atualiza o status na tela
        lbl_status.config(text=f'Último registro: {data}')
    except Exception as e:
        messagebox.showerror('Erro', f'Não foi possível registrar o evento: {e}')

    return data

# -----GUI------
root = tk.Tk()
root.title('Timebox Tracker')
root.geometry('400x320')

# Titulo
label_00 = tk.Label(
    root,
    text='Escolha o registro.',
    font=('Arial', 18, 'bold'),
    bg='#f0f2f5',
    fg='#333'
)
label_00.pack(pady=20)

# Estilo padrao dos botoes
button_style = {
    'font': ('Tahoma', 12),
    'width': 25,
    'height': 2,
    'bd': 1,
    'relief': 'groove'
}

# Botoes de acao
button_00 = tk.Button(
    root,
    text='💻 WORK',
    bg='#4CAF50',
    fg='white',
    **button_style,
    command=lambda: register_event('work')
)
button_00.pack(pady=5)

button_01 = tk.Button(
    root,
    text='🗫 REUNIÃO',
    bg="#ED4435",
    fg='white',
    **button_style,
    command=lambda: register_event('meeting')
)
button_01.pack(pady=5)

button_02 = tk.Button(
    root,
    text = '😴 REPOUSO',
    bg="#50bbe5",
    fg='white',
    **button_style,
    command=lambda: register_event('rest')
)
button_02.pack(pady=5)

# Barra de Status
lbl_status = tk.Label(
    root,
    text='Pronto para registrar.',
    font=('Arial', 9),
    bg='#f0f2f5',
    fg='#666'
)
lbl_status.pack(pady=10)

root.mainloop()