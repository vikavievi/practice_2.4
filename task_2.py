import tkinter as tk
from tkinter import messagebox
import requests
from PIL import Image, ImageTk
import io


def get_cat():
    try:
        response = requests.get("https://api.thecatapi.com/v1/images/search")
        response.raise_for_status()
        data = response.json()[0]
        url = data['url']
        show_image(url, "кота")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Не удалось загрузить кота: {str(e)}")


def get_dog():
    try:
        response = requests.get("https://dog.ceo/api/breeds/image/random")
        response.raise_for_status()
        data = response.json()
        url = data['message']
        show_image(url, "собаки")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Не удалось загрузить собаку: {str(e)}")


def show_image(url, animal):
    try:
        img_response = requests.get(url)
        img_response.raise_for_status()
        image = Image.open(io.BytesIO(img_response.content))
        image = image.resize((300, 300), Image.Resampling.LANCZOS)
        photo = ImageTk.PhotoImage(image)

        label_image.config(image=photo, text="")
        label_image.image = photo
        label_status.config(text=f"Вот случайная фотография {animal}!")

        messagebox.showinfo("Успех", f"Загружено фото {animal}!")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Не удалось показать изображение: {str(e)}")


root = tk.Tk()
root.title("Коты и собаки")
root.geometry("600x600")

tk.Button(root, text="Получить кота", command=get_cat, bg="orange", font=("Arial", 12)).pack(pady=20)
tk.Button(root, text="Получить собаку", command=get_dog, bg="brown", font=("Arial", 12)).pack(pady=20)

label_image = tk.Label(root, text="Нажмите кнопку для фото!", width=40, height=20, bg="lightgray")
label_image.pack(pady=20)

label_status = tk.Label(root, text="Ожидаю...", font=("Arial", 10))
label_status.pack()

root.mainloop()