import tkinter as tk
from PIL import Image, ImageTk, ImageEnhance
from pathlib import Path

# LYRIC PLAYER - timing mengikuti timestamp yang terlihat pada screenshot
# Simpan background.jpg di folder yang sama dengan file ini.

FOLDER = Path(__file__).resolve().parent
IMAGE_FILE = FOLDER / "background.jpg"

# WAKTU DALAM DETIK:
# 0, 4, 9, 13, 18, 22, 24, 26, 31, 36, 41, 45, 49
#
# Ganti teks "MASUKKAN LIRIK ..." dengan teks lirik yang kamu miliki.
# Jangan ubah angka waktunya jika ingin mengikuti timing screenshot.
TIMED_LYRICS = [
    (0,  "Just one ticket out of your heavy gaze"),
    (4,  "I want one ticket off of your carousel "),
    (9,  "I want one ticket out of your heavy gaze"),
    (13, "I want one ticket off of your carousel"),
    (18, "But you should know that I die slow"),
    (22, "Running through the halls of your haunted home"),
    (24, "And the toughest part is that we both know"),
    (26, "What happened to you"),
    (31, "Why you're out on your own"),
    (36, "Merry Christmas, please don't call"),
    (41, "Merry Christmas, I'm not yours at all"),
    (45, "Merry Christmas, please don't call me"),
    (49, "Please don't call me"),
]

BG = "#090910"
RED = "#e20e1b"
WHITE = "#ffffff"

root = tk.Tk()
root.title("Lyric Player")
root.geometry("760x500")
root.minsize(560, 380)
root.resizable(True, True)
root.configure(bg=BG)

canvas = tk.Canvas(root, bg=BG, highlightthickness=0)
canvas.pack(fill="both", expand=True)

photo = Image.open(IMAGE_FILE).convert("RGB")
photo = ImageEnhance.Brightness(photo).enhance(0.58)
photo_tk = None
photo_id = None

playing = False
start_time = 0
pause_offset = 0
next_index = 0
scheduled_id = None
current_box = []
status_id = None
time_id = None

# Titik kemunculan kotak (relatif terhadap ukuran jendela)
POSITIONS = [
    (0.20, 0.22), (0.72, 0.28), (0.45, 0.43),
    (0.22, 0.62), (0.76, 0.66), (0.50, 0.76),
    (0.82, 0.45), (0.30, 0.78), (0.58, 0.20),
    (0.68, 0.53), (0.16, 0.42), (0.52, 0.61),
    (0.80, 0.18),
]

def draw_background(event=None):
    global photo_tk, photo_id
    w = max(canvas.winfo_width(), 1)
    h = max(canvas.winfo_height(), 1)
    iw, ih = photo.size
    scale = max(w / iw, h / ih)
    resized = photo.resize(
        (int(iw * scale), int(ih * scale)),
        Image.Resampling.LANCZOS
    )
    x0 = (resized.width - w) // 2
    y0 = (resized.height - h) // 2
    resized = resized.crop((x0, y0, x0 + w, y0 + h))
    photo_tk = ImageTk.PhotoImage(resized)
    if photo_id is None:
        photo_id = canvas.create_image(0, 0, image=photo_tk, anchor="nw")
    else:
        canvas.itemconfigure(photo_id, image=photo_tk)
    canvas.tag_lower(photo_id)

def clear_current_box():
    for item in current_box:
        canvas.delete(item)
    current_box.clear()

def show_box(text, number):
    clear_current_box()
    w, h = canvas.winfo_width(), canvas.winfo_height()
    px, py = POSITIONS[number % len(POSITIONS)]
    x, y = int(w * px), int(h * py)
    box_w = min(max(220, len(text) * 13 + 42), int(w * 0.62))
    box_h = 72

    rect = canvas.create_rectangle(
        x - box_w / 2, y - box_h / 2,
        x + box_w / 2, y + box_h / 2,
        fill=RED, outline=""
    )
    label = canvas.create_text(
        x, y, text=text, fill=WHITE,
        font=("Arial", max(13, min(21, int(w / 36))), "bold"),
        width=box_w - 28, justify="center"
    )
    current_box.extend([rect, label])
    canvas.tag_raise(rect)
    canvas.tag_raise(label)

def elapsed_seconds():
    if playing:
        return pause_offset + (root.tk.call("clock", "milliseconds") - start_time) / 1000
    return pause_offset

def update_clock():
    if time_id is not None:
        canvas.itemconfigure(time_id, text=f"{elapsed_seconds():05.1f} s")

def tick():
    global next_index, scheduled_id
    if not playing:
        return

    elapsed = elapsed_seconds()

    # Tampilkan semua baris yang waktunya sudah tercapai.
    while next_index < len(TIMED_LYRICS) and elapsed >= TIMED_LYRICS[next_index][0]:
        show_box(TIMED_LYRICS[next_index][1], next_index)
        next_index += 1

    update_clock()

    if next_index >= len(TIMED_LYRICS):
        # Pertahankan baris terakhir selama 3 detik setelah muncul.
        last_time = TIMED_LYRICS[-1][0]
        if elapsed >= last_time + 3:
            stop()
            canvas.itemconfigure(status_id, text="SELESAI — tekan PLAY untuk mengulang")
            return

    scheduled_id = root.after(40, tick)

def play():
    global playing, start_time, scheduled_id, next_index, pause_offset
    if playing:
        return
    if next_index >= len(TIMED_LYRICS):
        restart()
        return
    playing = True
    start_time = root.tk.call("clock", "milliseconds")
    canvas.itemconfigure(status_id, text="PLAYING")
    tick()

def pause():
    global playing, pause_offset, scheduled_id
    if not playing:
        return
    pause_offset = elapsed_seconds()
    playing = False
    if scheduled_id is not None:
        root.after_cancel(scheduled_id)
        scheduled_id = None
    canvas.itemconfigure(status_id, text="PAUSED")

def stop():
    global playing, scheduled_id
    playing = False
    if scheduled_id is not None:
        root.after_cancel(scheduled_id)
        scheduled_id = None

def restart():
    global playing, start_time, pause_offset, next_index
    stop()
    clear_current_box()
    pause_offset = 0
    next_index = 0
    play()

def on_resize(event):
    draw_background()
    canvas.tag_lower(photo_id)
 

status_id = canvas.create_text(
    14, 14, anchor="nw", text="READY",
    fill=WHITE, font=("Arial", 10, "bold")
)
time_id = canvas.create_text(
    746, 14, anchor="ne", text="000.0 s",
    fill=WHITE, font=("Arial", 10, "bold")
)

controls = tk.Frame(root, bg="#090910")
controls.place(relx=0.5, rely=0.96, anchor="s")

def make_button(label, command):
    return tk.Button(
        controls, text=label, command=command,
        bg="#242431", fg=WHITE, activebackground=RED,
        activeforeground=WHITE, relief="flat",
        font=("Arial", 9, "bold"), padx=12, pady=5
    )

make_button("PLAY", play).pack(side="left", padx=4)
make_button("PAUSE", pause).pack(side="left", padx=4)
make_button("RESTART", restart).pack(side="left", padx=4)

root.bind("<space>", lambda event: play() if not playing else pause())
root.bind("<r>", lambda event: restart())
root.bind("<R>", lambda event: restart())
canvas.bind("<Configure>", on_resize)

draw_background()
root.after(600, play)  # langsung mulai otomatis saat program dibuka
root.mainloop()
