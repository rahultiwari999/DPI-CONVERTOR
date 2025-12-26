import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
import os

folder_path = ""  # global variable for selected folder

def select_folder():
    global folder_path
    folder_path = filedialog.askdirectory()
    if folder_path:
        folder_label.config(text=f"Selected: {folder_path}")
    else:
        folder_label.config(text="No folder selected")

def convert_images():
    global folder_path
    if not folder_path:
        messagebox.showwarning("No Folder", "Please select a folder first!")
        return

    try:
        new_dpi = int(dpi_entry.get())
        if new_dpi <= 0:
            raise ValueError("DPI must be positive")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid DPI value (positive number).")
        return

    converted_count = 0
    error_files = []

    output_folder = os.path.join(folder_path, "Converted_TIFF")
    os.makedirs(output_folder, exist_ok=True)

    for file_name in os.listdir(folder_path):
        if file_name.lower().endswith((".jpg", ".jpeg", ".png", ".tiff", ".bmp")):
            file_path = os.path.join(folder_path, file_name)
            try:
                img = Image.open(file_path)

                base, _ = os.path.splitext(file_name)
                output_path = os.path.join(output_folder, f"{base}.tiff")

                img.save(output_path, dpi=(new_dpi, new_dpi), format="TIFF", compression="tiff_lzw")

                converted_count += 1
            except Exception as e:
                error_files.append(file_name)

    if converted_count > 0:
        messagebox.showinfo("Success", f"{converted_count} images converted to TIFF ({new_dpi} DPI).\nSaved in 'Converted_TIFF' folder.")
    else:
        messagebox.showwarning("No Images", "No valid images found in the selected folder.")

    if error_files:
        messagebox.showerror("Errors", f"Failed to convert these files:\n{', '.join(error_files)}")

# Tkinter GUI
root = tk.Tk()
root.title("Batch DPI to TIFF Converter")
root.geometry("450x250")

label = tk.Label(root, text="Batch Image DPI to TIFF Converter", font=("Arial", 14))
label.pack(pady=10)

dpi_label = tk.Label(root, text="Enter DPI value:")
dpi_label.pack()

dpi_entry = tk.Entry(root, width=10, justify="center")
dpi_entry.insert(0, "300")  # Default 300 DPI
dpi_entry.pack(pady=5)

btn_select = tk.Button(root, text="Select Folder", command=select_folder, bg="blue", fg="white")
btn_select.pack(pady=5)

folder_label = tk.Label(root, text="No folder selected", fg="red")
folder_label.pack()

btn_convert = tk.Button(root, text="Convert to TIFF", command=convert_images, bg="green", fg="white")
btn_convert.pack(pady=20)

root.mainloop()
