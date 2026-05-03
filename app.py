import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
from detect_utils import process_image, process_video, process_webcam

# =========================
# WINDOW SETUP
# =========================
root = tk.Tk()
root.title("HeadCountAI")
root.geometry("750x650")
root.configure(bg="#12121c")

# =========================
# HEADER FRAME
# =========================
header = tk.Frame(root, bg="#12121c")
header.pack(pady=15)

title = tk.Label(header, text="HeadCountAI",
                 font=("Segoe UI", 26, "bold"),
                 fg="#00f5c9", bg="#12121c")
title.pack()

subtitle = tk.Label(header, text="Smart Crowd Analytics Dashboard",
                    font=("Segoe UI", 12),
                    fg="white", bg="#12121c")
subtitle.pack()

# =========================
# IMAGE DISPLAY CARD
# =========================
card = tk.Frame(root, bg="#1e1e2f", bd=2, relief="ridge")
card.pack(pady=20, padx=20, fill="both", expand=False)

panel = tk.Label(card, bg="#1e1e2f")
panel.pack(pady=15)

# =========================
# STATUS BAR
# =========================
status = tk.Label(root,
                  text="Status: Waiting...",
                  font=("Segoe UI", 11),
                  bg="#12121c",
                  fg="yellow")
status.pack(pady=5)

# =========================
# LOADING ANIMATION
# =========================
def show_loading(text):
    status.config(text=text, fg="orange")
    root.update()

# =========================
# BUTTON STYLE WITH HOVER
# =========================
def styled_button(parent, text, command, color):

    btn = tk.Button(parent,
                    text=text,
                    command=command,
                    font=("Segoe UI", 11, "bold"),
                    bg=color,
                    fg="black",
                    activebackground="#00c9a7",
                    width=22,
                    height=2,
                    bd=0,
                    relief="flat",
                    cursor="hand2")

    def on_enter(e):
        btn.config(bg="#00c9a7")

    def on_leave(e):
        btn.config(bg=color)

    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

    return btn

# =========================
# FUNCTIONS
# =========================
def upload_image():
    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.png *.jpeg")])

    if not file_path:
        return

    show_loading("Processing Image...")

    output_path, count = process_image(file_path)

    img = Image.open(output_path)
    img = img.resize((520, 350))
    img = ImageTk.PhotoImage(img)

    panel.config(image=img)
    panel.image = img

    status.config(text=f"✔ Image Processed | Heads: {count}", fg="#00f5c9")


def upload_video():
    file_path = filedialog.askopenfilename(
        filetypes=[("Video Files", "*.mp4 *.avi")])

    if not file_path:
        return

    messagebox.showinfo("Video Mode", "Press ESC to stop video")

    show_loading("Running Video Detection...")

    process_video(file_path)

    status.config(text="✔ Video Processing Completed", fg="#00f5c9")


def start_webcam():
    messagebox.showinfo("Live Mode", "Press ESC to stop camera")

    show_loading("Live Camera Running...")

    process_webcam()

    status.config(text="✔ Camera Stopped", fg="#00f5c9")

# =========================
# BUTTON FRAME (CENTERED)
# =========================
btn_frame = tk.Frame(root, bg="#12121c")
btn_frame.pack(pady=15)

btn1 = styled_button(btn_frame, "📷 Upload Image", upload_image, "#00f5c9")
btn1.grid(row=0, column=0, padx=10, pady=10)

btn2 = styled_button(btn_frame, "🎥 Upload Video", upload_video, "#00f5c9")
btn2.grid(row=0, column=1, padx=10, pady=10)

btn3 = styled_button(btn_frame, "📡 Live Camera", start_webcam, "#00f5c9")
btn3.grid(row=1, column=0, columnspan=2, pady=10)

# =========================
# FOOTER
# =========================
footer = tk.Label(root,
                  text="AI Crowd Monitoring • Real-Time Tracking",
                  font=("Segoe UI", 9),
                  bg="#12121c",
                  fg="gray")
footer.pack(side="bottom", pady=10)

# =========================
# RUN
# =========================
root.mainloop()