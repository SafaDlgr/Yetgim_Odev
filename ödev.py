# 1. Kütüphane ve Veri Yükleme:

import numpy as np
import pandas as pd

df = pd.read_csv("weather_data.csv")

print("********************** 2.Bölüm: Veriyi Keşfetme ************************************")

print(df.head(5))
print("*"* 50)
print(df.tail(5))
print("*"* 50)
print(df.describe())


print("*********************** 3.Bölüm: Sütun Seçimi **************************************")

selected_view = df[["Date","City","Temperature"]]
print(selected_view)
print("*"* 50)
print(df[["City", "Temperature"]])

print("*********************** 4.Bölüm: Basit Filtreleme ***********************************")

temperature_30 = df[df["Temperature"] > 30]
city_bursa = df[df["City"] == "Bursa"]

print(temperature_30)
print("*"* 50)
print(city_bursa)

print("*********************** 5. Bölüm: Mantıksal Operatörler ile Filtreleme ****************")

print(df[(df["City"] == "İstanbul") & (df["Humidity"] > 60)])
print("*"* 50)
print(df[(df["City"] == "Ankara") | (df["Temperature"] < 5)])
print("*"* 50)
print(df[(df["Temperature"] < 10) | (df["Humidity"] > 70)])

print("*********************** 6. Bölüm: Sıralama (Sorting) ************************************")

print(df.sort_values(by="Temperature", ascending=False).head(10))
print("*"* 50)
print(df.sort_values(by="Humidity", ascending=False))
print("*"* 50)
print(df.sort_values(by="City", ascending=True))

print("*********************** 7. Bölüm: Yeni Sütun Ekleme **************************************")

df["Temperature_F"] = (df["Temperature"] * 9/5) + 32
df["FeelsLike"] = df["Temperature"] - (df["Humidity"] / 100)
print(df)

print("*********************** 8. Bölüm: Gruplama (Grouping) ve Analiz:***************************")

print(df.groupby("City").size())
print("*"* 50)
print(df.groupby("City")["Temperature"].mean())

print("*********************** 9. Bölüm: En Yüksek/Düşük Değer Analizi ****************************")

print(df.loc[df["Temperature"].idxmax()])
print("*"* 50)
print(df.loc[df["Humidity"].idxmin()])

print("*********************** 10. Bölüm: Dışa Aktarma (Export) ************************************")

ortalama_sicaklik = df.groupby("City")["Temperature"].mean()
ortalama_sicaklik.to_excel("sehir_sicakliklari.xlsx")






















