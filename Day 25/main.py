# with open("weather_data.txt", "r") as file:
#     data= file.readlines()
# print(data)

import csv
temperature =[]
with open("weather_data.txt") as csvfile:
    data = csv.reader(csvfile)
    for row in data:
        print(row)
        if row[1] != "temp":
            temperature.append(int(row[1]))
    print(temperature)

import pandas

