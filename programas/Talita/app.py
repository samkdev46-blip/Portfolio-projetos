import asyncio
import edge_tts
import pygame
import threading
import tkinter as tk
from tkinter import scrolledtext

# Configurações da Voz
VOICE = "pt-BR-ThalitaNeural" # Ou "pt-BR-AntonioNeural"
OUTPUT_FILE = "fala.mp3"

class AppTalita:
    def __init__(self, root):
        self.root = root
        self.root.title("Projeto Talita - Narrador Neural")
        self.root.geometry("500x450")
        
        # Estética "Salomão" (Cores escuras e limpas)
        self.root.configure(bg="#1e1e1e")
        
        # Campo de Texto
        self.label = tk.Label(root, text="Cole seu texto abaixo:", bg="#1e1e1e", fg="white", font=("Arial", 12))
        self.label.pack(pady=10)
        
        self.text_area = scrolledtext.ScrolledText(root, width=50, height=10, font=("Arial", 11))
        self.text_area.pack(pady=10, padx=20)
        
        # Botões
        self.btn_frame = tk.Frame(root, bg="#1e1e1e")
        self.btn_frame.pack(pady=20)
        
        self.play_btn = tk.Button(self.btn_frame, text="Ouvir Talita", command=self.start_speaking, bg="#4CAF50", fg="white", width=12)
        self.play_btn.grid(row=0, column=0, padx=5)
        
        self.pause_btn = tk.Button(self.btn_frame, text="Pausar/Retomar", command=self.toggle_pause, bg="#FF9800", fg="white", width=12)
        self.pause_btn.grid(row=0, column=1, padx=5)

        pygame.mixer.init()
        self.paused = False

    async def generate_voice(self, text):
        communicate = edge_tts.Communicate(text, VOICE)
        await communicate.save(OUTPUT_FILE)
        
        pygame.mixer.music.load(OUTPUT_FILE)
        pygame.mixer.music.play()

    def start_speaking(self):
        text = self.text_area.get("1.0", tk.END).strip()
        if text:
            # Roda a geração de voz em uma thread separada para não travar a janela
            threading.Thread(target=lambda: asyncio.run(self.generate_voice(text)), daemon=True).start()

    def toggle_pause(self):
        if self.paused:
            pygame.mixer.music.unpause()
            self.paused = False
        else:
            pygame.mixer.music.pause()
            self.paused = True

if __name__ == "__main__":
    root = tk.Tk()
    app = AppTalita(root)
    root.mainloop()