import tkinter as tk
from tkinter import ttk, messagebox
import string, secrets  # string: conjuntos de caracteres | secrets: geração segura (criptográfica)

# =========================================================
# Classe principal da aplicação
# =========================================================

class GeradorSenhaPro(tk.Tk):
    def __init__(self):
        super().__init__()

        # --- Configurações da janela principal ---
        self.title("SecureKeyBuilder")
        self.geometry("420x520")
        self.configure(padx=25, pady=20)

        # Cria toda a interface gráfica
        self._setup_ui()

    # =====================================================
    # Criação e organização da interface gráfica (UI)
    # =====================================================

    def _setup_ui(self):
        # --- Entrada do tamanho da senha ---
        ttk.Label(
            self,
            text="Tamanho da Senha:",
            font=("Segoe UI", 10, "bold")
        ).pack(pady=5)

        self.ent_tamanho = ttk.Entry(self, width=10, justify="center")
        self.ent_tamanho.insert(0, "16")  # Valor padrão
        self.ent_tamanho.pack()

        # --- Variáveis de controle das opções ---
        # BooleanVar permite ligar/desligar opções via Checkbutton
        self.var_mai = tk.BooleanVar(value=True)  # Letras maiúsculas
        self.var_num = tk.BooleanVar(value=True)  # Números
        self.var_esp = tk.BooleanVar(value=True)  # Símbolos

        # --- Área de seleção de opções ---
        frame_check = ttk.Frame(self)
        frame_check.pack(pady=10)

        ttk.Checkbutton(
            frame_check,
            text="Letras MAIÚSCULAS",
            variable=self.var_mai
        ).pack(anchor="w")

        ttk.Checkbutton(
            frame_check,
            text="Números (0-9)",
            variable=self.var_num
        ).pack(anchor="w")

        ttk.Checkbutton(
            frame_check,
            text="Símbolos (@#$)",
            variable=self.var_esp
        ).pack(anchor="w")

        # Separador visual
        ttk.Separator(self).pack(fill="x", pady=15)

        # --- Campo de exibição da senha gerada ---
        self.ent_resultado = ttk.Entry(
            self,
            font=("Consolas", 14),
            justify="center"
        )
        self.ent_resultado.pack(fill="x", pady=5)

        # --- Indicador visual de força da senha ---
        self.bar_forca = ttk.Progressbar(
            self,
            length=200,
            mode='determinate'
        )
        self.bar_forca.pack(fill="x", pady=(10, 0))

        self.lbl_forca = ttk.Label(
            self,
            text="Força: ---",
            font=("Segoe UI", 9, "italic")
        )
        self.lbl_forca.pack(pady=5)

        # --- Botões de ação ---
        ttk.Button(
            self,
            text="⚡ Gerar Senha",
            command=self._gerar
        ).pack(fill="x", pady=5)

        ttk.Button(
            self,
            text="📋 Copiar para Área de Transferência",
            command=self._copiar
        ).pack(fill="x", pady=5)

    # =====================================================
    # Avaliação simples da força da senha
    # =====================================================

    def _avaliar_forca(self, senha, tamanho):
        # Pontuação baseada em critérios básicos
        score = 0

        if tamanho >= 8:
            score += 20
        if tamanho >= 12:
            score += 20
        if any(c in string.ascii_uppercase for c in senha):
            score += 20
        if any(c in string.digits for c in senha):
            score += 20
        if any(c in string.punctuation for c in senha):
            score += 20

        # Atualiza a barra de progresso
        self.bar_forca['value'] = score

        # Atualiza texto e cor conforme a pontuação
        if score <= 40:
            self.lbl_forca.config(
                text="Força: Fraca 🔴",
                foreground="red"
            )
        elif score <= 60:
            self.lbl_forca.config(
                text="Força: Moderada 🟡",
                foreground="#b8860b"  # DarkGoldenRod
            )
        else:
            self.lbl_forca.config(
                text="Força: Forte 🟢",
                foreground="green"
            )

    # =====================================================
    # Geração da senha
    # =====================================================

    def _gerar(self):
        # Conjunto base (sempre letras minúsculas)
        chars = string.ascii_lowercase

        # Adiciona caracteres conforme opções marcadas
        if self.var_mai.get():
            chars += string.ascii_uppercase
        if self.var_num.get():
            chars += string.digits
        if self.var_esp.get():
            chars += string.punctuation

        try:
            # Validação do tamanho informado
            tamanho = int(self.ent_tamanho.get())
            if not 4 <= tamanho <= 128:
                raise ValueError

            # Geração segura da senha
            senha = "".join(
                secrets.choice(chars) for _ in range(tamanho)
            )

            # Exibe a senha no campo
            self.ent_resultado.delete(0, tk.END)
            self.ent_resultado.insert(0, senha)

            # Atualiza o medidor de força
            self._avaliar_forca(senha, tamanho)

        except ValueError:
            # Erro de validação do tamanho
            messagebox.showerror(
                "Erro",
                "Use um número entre 4 e 128."
            )

    # =====================================================
    # Copiar senha para a área de transferência
    # =====================================================

    def _copiar(self):
        senha = self.ent_resultado.get()

        if senha:
            self.clipboard_clear()
            self.clipboard_append(senha)
            messagebox.showinfo(
                "Copiado",
                "Senha pronta para uso!"
            )

# =========================================================
# Ponto de entrada da aplicação
# =========================================================

if __name__ == "__main__":
    GeradorSenhaPro().mainloop()
