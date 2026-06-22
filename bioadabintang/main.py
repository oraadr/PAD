import customtkinter as ctk
from PIL import Image
import tkinter.font as tkfont


# ==========================
# SETTING & RESPONSIVE WINDOW
# ==========================
ctk.set_appearance_mode("dark")  # Mode gelap otomatis memberikan kesan mewah & tech-forward
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Executive Student Profile - Premium Edition")
app.geometry("1280x850")
app.minsize(1024, 768)
app.fonts = tkfont.families()

# ==========================
# PALET WARNA ULTRA LUXURY (Deep Slate & Royal Gold)
# ==========================
BG_MAIN     = "#090D16"  # Hitam kebiruan sangat pekat (Midnight Blue Deep)
CARD_BG     = "#131C2E"  # Navy Slate untuk kontras kartu utama
SUB_CARD    = "#1C263F"  # Kontainer dalam yang lebih terang
GOLD_ACCENT = "#E5BA73"  # Emas elegan (tidak terlalu kuning norak)
TEXT_WHITE  = "#F8FAFC"  # Putih mutiara untuk teks utama
TEXT_MUTED  = "#94A3B8"  # Abu-abu elegan untuk sub-teks

app.configure(fg_color=BG_MAIN)

# ==========================
# MAIN SCROLLABLE CONTAINER
# ==========================
container = ctk.CTkScrollableFrame(
    app,
    fg_color="transparent"
)
container.pack(fill="both", expand=True, padx=40, pady=30)

# ==========================
# MAIN CANVAS (THE PROFILE BLOCK)
# ==========================
main_card = ctk.CTkFrame(
    container,
    width=1100,
    fg_color=CARD_BG,
    corner_radius=24,
    border_width=1,
    border_color="#243454"
)
main_card.pack(pady=10, ipady=20)

# ----------------------------------------------------------
# LAYOUT SPLITTER: Menggunakan Grid untuk Efek Dashboard Mahal
# ----------------------------------------------------------
main_card.grid_columnconfigure(0, weight=4)  # Kolom Kiri (Profil & Biodata)
main_card.grid_columnconfigure(1, weight=5)  # Kolom Kanan (Resume & Progress)

# ==========================================================
# [KOLOM KIRI]: PROFIL UTAMA & INFORMASI PRIBADI
# ==========================================================
left_column = ctk.CTkFrame(main_card, fg_color="transparent")
left_column.grid(row=0, column=0, sticky="nsew", padx=(30, 15), pady=30)

# Avatar Wrapper (Placeholder Bulat Sempurna jika foto tidak ada)
try:
    profile_img = ctk.CTkImage(
        light_image=Image.open("foto.jpeg"),
        dark_image=Image.open("foto.jpeg"),
        size=(180, 180)
    )
    foto = ctk.CTkLabel(left_column, image=profile_img, text="")
except:
    foto = ctk.CTkLabel(
        left_column,
        text="AF",
        width=160,
        height=160,
        corner_radius=80,
        fg_color=GOLD_ACCENT,
        text_color=BG_MAIN,
        font=("Montserrat", 48, "bold")
    )
foto.pack(pady=(10, 15))

# Nama & Title
ctk.CTkLabel(
    left_column,
    text="Saskeh Ganteng",
    font=("Cinzel", 28, "bold") if "Cinzel" in app.fonts else ("Segoe UI", 28, "bold"),
    text_color=GOLD_ACCENT
).pack()

ctk.CTkLabel(
    left_column,
    text="Mahasiswa Teknik Informatika",
    font=("Segoe UI", 14, "italic"),
    text_color=TEXT_MUTED
).pack(pady=(0, 25))

# Info Box (Data Grid List)
info_box = ctk.CTkFrame(left_column, fg_color=SUB_CARD, corner_radius=16)
info_box.pack(fill="x", ipady=10)

data_pribadi = [
    ("👤 Nama Lengkap", "Saskeh Uchiha"),
    ("🎓 NIM", "23260052"),
    ("💻 Program Studi", "Teknik Informatika"),
    ("🏢 Fakultas", "Fakultas Teknik dan Ilmu Komputer"),
    ("🏫 Universitas", "UNUSIA"),
    ("🎂 TTL", "konoha, 69 Mei 2004"),
    ("👨 Jenis Kelamin", "Laki-Laki"),
    ("📍 Alamat", "Tangerang, Banten"),
    ("📧 Email", "saskehganteng@email.com"),
    ("📱 No. Telepon", "081122334455"),
    ("🎮 Hobi", "Coding, Gaming, Hiking")
]

for label, value in data_pribadi:
    row = ctk.CTkFrame(info_box, fg_color="transparent")
    row.pack(fill="x", padx=15, pady=5)
    
    ctk.CTkLabel(
        row, text=label, width=130, anchor="w",
        font=("Segoe UI", 12, "bold"), text_color=TEXT_MUTED
    ).pack(side="left")
    
    ctk.CTkLabel(
        row, text=value, anchor="w",
        font=("Segoe UI", 12), text_color=TEXT_WHITE
    ).pack(side="left", fill="x", expand=True)

# ==========================================================
# [KOLOM KANAN]: HIGHLIGHTS, EDUCATION, SKILLS
# ==========================================================
right_column = ctk.CTkFrame(main_card, fg_color="transparent")
right_column.grid(row=0, column=1, sticky="nsew", padx=(15, 30), pady=30)

# Section: Tentang Saya
about_box = ctk.CTkFrame(right_column, fg_color=SUB_CARD, corner_radius=16)
about_box.pack(fill="x", pady=(0, 20), ipady=10)

ctk.CTkLabel(
    about_box, text="PROFESSIONAL PROFILE", 
    font=("Segoe UI", 13, "bold"), text_color=GOLD_ACCENT
).pack(anchor="w", padx=20, pady=(15, 5))

ctk.CTkLabel(
    about_box,
    text="Saya adalah mahasiswa Teknik Informatika yang berfokus pada pengembangan web ekosistem modern, machine learning, dan manajemen basis data. Memiliki dedikasi tinggi untuk mengeksplorasi arsitektur teknologi baru dan menciptakan solusi digital yang elegan, bernilai tinggi, serta berdampak luas.",
    justify="left", wraplength=480, font=("Segoe UI", 13), text_color=TEXT_WHITE
).pack(anchor="w", padx=20, pady=(0, 10))

# Section: Riwayat Pendidikan
edu_box = ctk.CTkFrame(right_column, fg_color=SUB_CARD, corner_radius=16)
edu_box.pack(fill="x", pady=(0, 20), ipady=10)

ctk.CTkLabel(
    edu_box, text="EDUCATION HISTORY", 
    font=("Segoe UI", 13, "bold"), text_color=GOLD_ACCENT
).pack(anchor="w", padx=20, pady=(15, 10))

riwayat = [
    ("Universitas Nahdlatul Ulama Indonesia", "S1 - Teknik Informatika (Current)"),
    ("SMAN 08 Jakarta", "MIPA (Graduated)"),
    ("SMPN 05 Jakarta", "Graduated"),
    ("SDN 01 Jakarta", "Graduated")
]

for sekolah, detail in riwayat:
    item_row = ctk.CTkFrame(edu_box, fg_color="transparent")
    item_row.pack(fill="x", padx=20, pady=4)
    
    ctk.CTkLabel(
        item_row, text=f"✦ {sekolah}", 
        font=("Segoe UI", 13, "bold"), text_color=TEXT_WHITE
    ).pack(anchor="w")
    
    ctk.CTkLabel(
        item_row, text=f"   {detail}", 
        font=("Segoe UI", 11), text_color=TEXT_MUTED
    ).pack(anchor="w")

# Section: Core Skills
skill_box = ctk.CTkFrame(right_column, fg_color=SUB_CARD, corner_radius=16)
skill_box.pack(fill="x", pady=(0, 10), ipady=10)

ctk.CTkLabel(
    skill_box, text="EXPERTISE & SKILLS", 
    font=("Segoe UI", 13, "bold"), text_color=GOLD_ACCENT
).pack(anchor="w", padx=20, pady=(15, 10))

skills = {
    "Python & Data Science": 0.90,
    "Laravel Framework": 0.85,
    "MySQL & Database Architecture": 0.80,
    "Modern UI/UX (HTML/CSS/Tailwind)": 0.95
}

for nama, nilai in skills.items():
    lbl_row = ctk.CTkFrame(skill_box, fg_color="transparent")
    lbl_row.pack(fill="x", padx=20)
    
    ctk.CTkLabel(lbl_row, text=nama, font=("Segoe UI", 12), text_color=TEXT_WHITE).pack(side="left")
    ctk.CTkLabel(lbl_row, text=f"{int(nilai*100)}%", font=("Segoe UI", 11, "bold"), text_color=GOLD_ACCENT).pack(side="right")

    bar = ctk.CTkProgressBar(
        skill_box, 
        progress_color=GOLD_ACCENT, 
        fg_color=BG_MAIN,
        height=6
    )
    bar.pack(fill="x", padx=20, pady=(4, 12))
    bar.set(nilai)

# ==========================
# BUTTON ACTION (PREMIUM STYLING)
# ==========================
btn_exit = ctk.CTkButton(
    container,
    text="CLOSE APPLICATION",
    width=250,
    height=48,
    corner_radius=24,
    fg_color="transparent",
    hover_color="#1F2E4D",
    border_width=1.5,
    border_color=GOLD_ACCENT,
    text_color=GOLD_ACCENT,
    font=("Segoe UI", 13, "bold"),
    command=app.destroy
)
btn_exit.pack(pady=30)

app.mainloop()