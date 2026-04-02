import tkinter as tk
from tkinter import messagebox
import requests
from PIL import Image, ImageTk
import io


def get_weather():
    city = entry_city.get().strip()
    if not city:
        messagebox.showerror("Ошибка", "Введите название города!")
        return

    api_key = 'c2209351cc2adebfa1b7d5ebc7dbc3c2'
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric&lang=ru"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        temp = data['main']['temp']
        description = data['weather'][0]['description']
        icon_code = data['weather'][0]['icon']

        icon_url = f"http://openweathermap.org/img/wn/{icon_code}@2x.png"
        icon_response = requests.get(icon_url)
        icon_image = Image.open(io.BytesIO(icon_response.content))
        icon_image = icon_image.resize((100, 100), Image.Resampling.LANCZOS)
        photo = ImageTk.PhotoImage(icon_image)

        label_temp.config(text=f"Температура: {temp}°C")
        label_desc.config(text=f"Погода: {description.capitalize()}")
        label_icon.config(image=photo, text="")
        label_icon.image = photo

        messagebox.showinfo("Успех", f"Погода для {city}: {temp}°C, {description}")

    except requests.exceptions.RequestException as e:
        messagebox.showerror("Ошибка сети", f"Не удалось получить данные: {str(e)}")
    except KeyError:
        messagebox.showerror("Ошибка", "Город не найден. Проверьте название.")


root = tk.Tk()
root.title("Погода в городе")
root.geometry("400x300")

tk.Label(root, text="Введите город:").pack(pady=10)
entry_city = tk.Entry(root, width=30)
entry_city.pack(pady=5)

tk.Button(root, text="Получить погоду", command=get_weather, bg="lightblue").pack(pady=10)

label_temp = tk.Label(root, text="Температура: --", font=("Arial", 14))
label_temp.pack(pady=5)
label_desc = tk.Label(root, text="Погода: --", font=("Arial", 12))
label_desc.pack(pady=5)
label_icon = tk.Label(root, text="Иконка появится здесь")
label_icon.pack(pady=10)

root.mainloop()