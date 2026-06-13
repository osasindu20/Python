from pydoc import text
from tkinter import *
import tkinter as tk
from wsgiref import headers
from geopy.geocoders import Nominatim
from tkinter import ttk,messagebox
from timezonefinder import TimezoneFinder
from datetime import datetime
import requests
import pytz
import os
import sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))

root=Tk()
root.title("Weather App")
root.geometry("900x500+300+200")
root.resizable(False,False)

from bs4 import BeautifulSoup
import requests

def getweather():
    global clock, name, w, h, d, p
    city = textfield.get()
    
    url = f"https://wttr.in/{city}?format=j1"
    
    try:
        res = requests.get(url)
        data = res.json()
        
        current_condition = data['current_condition'][0]
        temp = current_condition['temp_C']
        weather_desc = current_condition['weatherDesc'][0]['value']
        
        humidity = current_condition['humidity']
        wind_speed = current_condition['windspeedKmph']
        pressure = current_condition['pressure']
        
        clock.config(text=f"{temp}°C")
        name.config(text=f"{city.upper()} - {weather_desc}")
        
        w.config(text=f"{wind_speed} km/h")
        h.config(text=f"{humidity} %")
        d.config(text=weather_desc)
        p.config(text=f"{pressure} mb")
        
    except Exception as e:
        print("Error:", e)
        name.config(text="Error fetching data")

#search box
Search_image=PhotoImage(file="search.png")
myimage=Label(image=Search_image)
myimage.place(x=20,y=20)

textfield=tk.Entry(root,justify="center",width=17,font=("poppins",25,"bold"),bg="#404040",border=0,fg="white")
textfield.place(x=50,y=40)
textfield.focus()

Search_icon=PhotoImage(file="search_icon.png")
myimage_icon=Button(image=Search_icon,borderwidth=0,cursor="hand2",bg="#404040",command=getweather)
myimage_icon.place(x=380,y=39)

#logo
Logo_image=PhotoImage(file="logo.png")
logo=Label(image=Logo_image)
logo.place(x=50,y=100)

#Bottom box
Frame_image=PhotoImage(file="box.png")
frame_myimage=Label(image=Frame_image)
frame_myimage.place(x=60,y=380)

#time
name=Label(root,font=("arial",15,"bold"))
name.place(x=520,y=190)
clock=Label(root,font=("Helvetica",20))
clock.place(x=520,y=230)

#label

label1 = Label(root, text="WIND", font=("Helvetica", 13, "bold"), fg="white", bg="#00A2E8")
label1.place(x=80, y=400)

label2 = Label(root, text="HUMIDITY", font=("Helvetica", 13, "bold"), fg="white", bg="#00A2E8")
label2.place(x=260, y=400)

label3 = Label(root, text="DESCRIPTION", font=("Helvetica", 13, "bold"), fg="white", bg="#00A2E8")
label3.place(x=450, y=400)

label4 = Label(root, text="PRESSURE", font=("Helvetica", 13, "bold"), fg="white", bg="#00A2E8")
label4.place(x=720, y=400)

w = Label(text="...", font=("Helvetica", 13, "bold"), fg="#282828", bg="#00A2E8")
w.place(x=80, y=435)

h = Label(text="...", font=("Helvetica", 13, "bold"), fg="#282828", bg="#00A2E8")
h.place(x=260, y=435)

d = Label(text="...", font=("Helvetica", 11, "bold"), fg="#282828", bg="#00A2E8")
d.place(x=450, y=437) 

p = Label(text="...", font=("Helvetica", 13, "bold"), fg="#282828", bg="#00A2E8")
p.place(x=720, y=435)

root.mainloop()