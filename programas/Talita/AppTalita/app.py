import asyncio
import edge_tts
import pygame
import threading
import os
import shutil
import tkinter as tk
from tkinter import scrolledtext, messagebox, filedialog

# Configuração
VOICE = "pt-BR-ThalitaNeural"
TEMP_FILE = "temp_audio.mp3"

class AppTalita:
    def __init__(self, root):
        self.root = root
        self.root.title("TALITA - Crystal Edition")
        self.root.geometry("600x550")
        
        # --- EFEITO MX LINUX (TRANSLÚCIDO) ---
        self.root.configure(bg="#121212")
        self.root.attributes('-alpha', 0.85)  # Efeito de transparência
        
        # Título Dourado Estilo Salomão
        tk.Label(root, text="PROJETO TALITA", font=("Courier", 20, "bold"), 
                 bg="#121212", fg="#FFD700").pack(pady=15)
        
        # Área de Texto (Letras Douradas)
        self.text_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, width=60, height=12, 
                                                  font=("Arial", 12), bg="#1e1e1e", 
                                                  fg="#FFD700", insertbackground="#FFD700")
        self.text_area.pack(pady=10, padx=20)

        # Frame de Controles
        self.controls = tk.Frame(root, bg="#121212")
        self.controls.pack(pady=20)

        # Estilo dos Botões
        btn_params = {"width": 12, "font": ("Arial", 10, "bold"), "fg": "black"}

        self.btn_play = tk.Button(self.controls, text="OUVIR", command=self.start_thread, 
                                  bg="#FFD700", **btn_params)
        self.btn_play.grid(row=0, column=0, padx=5)

        self.btn_pause = tk.Button(self.controls, text="PAUSAR", command=self.pause_audio, 
                                   bg="#DAA520", **btn_params)
        self.btn_pause.grid(row=0, column=1, padx=5)

        self.btn_resume = tk.Button(self.controls, text="RETOMAR", command=self.resume_audio, 
                                    bg="#B8860B", **btn_params)
        self.btn_resume.grid(row=0, column=2, padx=5)

        # Botão de Download
        self.btn_download = tk.Button(root, text="📥 BAIXAR ÁUDIO GERADO", 
                                      command=self.download_audio, bg="#4CAF50", 
                                      fg="white", font=("Arial", 10, "bold"), width=30)
        self.btn_download.pack(pady=10)

        pygame.mixer.init()

    def start_thread(self):
        """Inicia a fala em segundo plano para não congelar a janela translúcida"""
        text = self.text_area.get("1.0", tk.END).strip()
        if not text:
            messagebox.showwarning("Aviso", "Escreva algo para a Talita ler!")
            return
        threading.Thread(target=self.run_tts, args=(text,), daemon=True).start()

    def run_tts(self, text):
        """Executa a geração assíncrona e inicia o áudio"""
        asyncio.run(self.generate_audio(text))
        if os.path.exists(TEMP_FILE):
            pygame.mixer.music.load(TEMP_FILE)
            pygame.mixer.music.play()

    async def generate_audio(self, text):
        """Lógica com fatiamento de segurança para textos longos"""
        # Garante que o arquivo esteja livre para escrita
        if pygame.mixer.music.get_busy():
            pygame.mixer.music.stop()
        pygame.mixer.music.unload()
        
        # Limite de segurança: 10.000 caracteres (aprox. 1h de fala)
        MAX_CHARS = 10000 
        
        if len(text) > MAX_CHARS:
            text = text[:MAX_CHARS]
            print("⚠️ Texto muito longo! A Talita lerá os primeiros 10.000 caracteres.")

        communicate = edge_tts.Communicate(text, VOICE)
        await communicate.save(TEMP_FILE)

    def pause_audio(self):
        pygame.mixer.music.pause()

    def resume_audio(self):
        pygame.mixer.music.unpause()

    def download_audio(self):
        """Salva o áudio gerado no local escolhido pelo usuário"""
        if os.path.exists(TEMP_FILE):
            file_path = filedialog.asksaveasfilename(defaultextension=".mp3",
                                                     filetypes=[("Arquivos de Áudio", "*.mp3")],
                                                     title="Salvar narração da Talita")
            if file_path:
                shutil.copy(TEMP_FILE, file_path)
                messagebox.showinfo("Sucesso", "O áudio da Talita foi salvo!")
        else:
            messagebox.showerror("Erro", "Primeiro clique em 'OUVIR' para gerar o áudio.")

if __name__ == "__main__":
    root = tk.Tk()
    app = AppTalita(root)
    root.mainloop()