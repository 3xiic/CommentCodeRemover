import re
import tkinter as tk
from tkinter import filedialog

def remove_java_comments(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as f:
        code = f.read()

    code_without_comments = re.sub(r"(//.*?$)|(/\*[\s\S]*?\*/)", '', code, flags=re.MULTILINE)

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(code_without_comments)

    print(f"Comentarios de codigo removidos, archivo guardado como: {output_file}")

root = tk.Tk()
root.withdraw()

input_file = filedialog.askopenfilename(
    title="Selecciona el archivo .java",
    filetypes=[("Java Files", "*.java"), ("All Files", "*.*")]
)

output_file = filedialog.asksaveasfilename(
    title="Guardar archivo sin comentarios como: ",
    defaultextension=".java",
    filetypes=[("Java Files", "*.java"), ("All Files", "*.*")]
)

if input_file and output_file:
    remove_java_comments(input_file, output_file)
else:
    print("Ningun archivo seleccionado")
