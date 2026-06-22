# ---- Palet warna (tema Nordic Mint / Cyber Forest) ----
BG = "#f0f4f1"        # latar utama (mint sangat lembut/minty-gray)
CARD = "#ffffff"      # latar kartu
PRIMARY = "#0f766e"   # teal/emerald tua (aksen utama yang profesional)
PRIMARY_DARK = "#115e59"
TEXT = "#0f172a"      # slate gelap (teks utama)
MUTED = "#64748b"     # abu-abu (teks keterangan)
SUCCESS = "#10b981"   # hijau mint terang/emerald
WARNING = "#f59e0b"   # amber hangat
DANGER = "#f43f5e"    # rose merah
INFO = "#06b6d4"      # cyan/biru laut

# warna pendukung
ACCENT_SOFT = "#ccfbf1"   # mint muda (subtitle di header)
STRIPE = "#f8fafc"        # baris ganjil tabel (slate super light)
SELECT = "#ccfbf1"        # baris terpilih (senada mint)
BORDER = "#cbd5e1"        # garis tepi input (slate light)

FONT = "Segoe UI"
FONT_HEAD = "Segoe UI Semibold"

import tkinter as tk
from tkinter import ttk

def setup_styles(root):
    """Atur tema global + style Treeview. Panggil sekali saat app mulai."""
    root.configure(bg=BG)
    style = ttk.Style()
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass

    style.configure(
        "Treeview",
        rowheight=34,
        font=(FONT, 11),
        background=CARD,
        fieldbackground=CARD,
        borderwidth=0,
    )
    style.configure(
        "Treeview.Heading",
        font=(FONT_HEAD, 11, "bold"),
        background=PRIMARY,
        foreground="white",
        relief="flat",
        padding=10,
    )
    style.map("Treeview.Heading", background=[("active", PRIMARY_DARK)])
    style.map("Treeview", background=[("selected", SELECT)],
              foreground=[("selected", TEXT)])

    # Combobox senada tema
    style.configure(
        "TCombobox",
        fieldbackground=CARD,
        background=CARD,
        bordercolor=BORDER,
        arrowcolor=PRIMARY,
        padding=5,
    )
    return style


def make_button(parent, text, command, color=PRIMARY, width=16, fg="white"):
    """Tombol flat modern (pill) + efek hover."""
    btn = tk.Button(
        parent,
        text=text,
        command=command,
        font=(FONT, 10, "bold"),
        bg=color,
        fg=fg,
        activebackground=color,
        activeforeground=fg,
        relief="flat",
        cursor="hand2",
        width=width,
        bd=0,
        pady=10,
        padx=8,
    )

    def _on_enter(_):
        btn.configure(bg=_darken(color))

    def _on_leave(_):
        btn.configure(bg=color)

    btn.bind("<Enter>", _on_enter)
    btn.bind("<Leave>", _on_leave)
    return btn


def stat_card(parent, judul, nilai, warna=PRIMARY):
    """Kartu statistik dengan aksen garis samping. Return (frame, label_nilai)."""
    card = tk.Frame(parent, bg=CARD, highlightbackground=BORDER, highlightthickness=1)
    # aksen garis tebal di sisi kiri kartu
    tk.Frame(card, bg=warna, width=5).pack(side="left", fill="y")
    isi = tk.Frame(card, bg=CARD, padx=18, pady=14)
    isi.pack(side="left", fill="both", expand=True)
    tk.Label(isi, text=judul.upper(), font=(FONT, 9, "bold"),
             bg=CARD, fg=MUTED).pack(anchor="w")
    lbl = tk.Label(isi, text=str(nilai), font=(FONT_HEAD, 24, "bold"),
                   bg=CARD, fg=warna)
    lbl.pack(anchor="w")
    return card, lbl


def _darken(hex_color, factor=0.85):
    """Gelapkan warna hex sedikit (buat efek hover)."""
    hex_color = hex_color.lstrip("#")
    r, g, b = (int(hex_color[i:i + 2], 16) for i in (0, 2, 4))
    r, g, b = (int(c * factor) for c in (r, g, b))
    return f"#{r:02x}{g:02x}{b:02x}"