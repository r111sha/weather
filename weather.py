import requests
import tkinter as tk
from tkintermapview import TkinterMapView
from config import TOKEN


class Weather:
    def __init__(self):
        self.api_key = TOKEN
        self.window = tk.Tk()
        self.window.title('Weather')
        self.window.geometry('1024x768+448+156')
        print('создание окна')
        # Фрейм ввода
        self.top_frame = tk.Frame(self.window, height=100)
        self.top_frame.pack(fill="x", padx=10, pady=5)

        tk.Label(self.top_frame, text="Введите адрес:", font=("Arial", 12)).grid(row=0, column=0,
                                                                                 padx=5, pady=5, sticky="w")
        self.address_entry = tk.Entry(self.top_frame, font=("Arial", 12), width=30)
        self.address_entry.grid(row=0, column=1, padx=5, pady=5)

        self.search_button = tk.Button(self.top_frame, text="Найти", font=("Arial", 12), command=self.search_city)
        self.search_button.grid(row=0, column=2, padx=5, pady=5)

        self.weather_info_label = tk.Label(self.top_frame, text="Выберите место на карте", font=("Arial", 12))
        self.weather_info_label.grid(row=1, column=0, columnspan=3, pady=5)

        self.map = TkinterMapView(self.window)
        self.map.pack(expand=True, fill='both')
        self.lat, self.lon = 56.0245535, 37.8567202
        self.map.set_position(self.lat, self.lon)
        self.map.set_zoom(10)
        self.map.add_left_click_map_command(self.search_click)
        self.info = None

    def search_city(self):
        city = self.address_entry.get()
        print(city)
        if city:
            url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api_key}&units=metric&lang=ru'
            self.search(url)

    def search_click(self, coords):
        self.lat, self.lon = coords
        url = (f'https://api.openweathermap.org/data/2.5/weather?lat={self.lat}&lon={self.lon}&appid={self.api_key}'
               f'&units=metric&lang=ru')
        self.search(url)

    def search(self, url):
        try:
            response = requests.get(url)
            data = response.json()
            print(data)
            self.info = {
                'name': data['name'] if data['name'] else 'Неизвестное место',
                'temp': round(data['main']['temp']),
                'desc': data['weather'][0]['description']
            }
            self.lat, self.lon = data['coord']['lat'], data['coord']['lon']
            self.map.set_zoom(10)
            print(self.info)
            self.map.set_position(self.lat, self.lon)
            self.weather_info_label.configure(text=f'{self.info["name"]}: {self.info["temp"]} ℃, {self.info["desc"]}')
        except:
            self.weather_info_label.configure(text='Не удалось получить информацию')

    def run(self):
        self.window.mainloop()


if __name__ == '__main__':
    weather = Weather()
    print(weather.__dict__)
    weather.run()
