# with open("weather_data.csv") as file:
#     data = file.readlines()
#     print(data)

# import csv
#
# with open("weather_data.csv") as data_file:
#     data = csv.reader(data_file)
#     temperatures = []
#     for row in data:
#         if row[1] != "temp":
#             temperatures.append(int(row[1]))
#         # print(row[1])
#
#     print(temperatures)

# import pandas
#
# data = pandas.read_csv("weather_data.csv")
# print(type(data))
# print(data['temp'])

# data_dict = data.to_dict()
# print(data_dict)

# print(data['temp'].to_list())

# avg = data['temp'].mean()
#
# print(avg)

# print(sum(data['temp']/len(data)))

# print(data["temp"].max())

# print(data[data.day == "Monday"])

# max_tmp = data['temp'].max()

# print(data[data.temp == max_tmp])

# monday = data[data.day == "Monday"]
# print(monday.temp * (9/5)+32)

# data_dict = {
#     "students":['Amy',"James","Angela"],
#     "scores":[76,56,65]
# }

# print(data_dict)
# converted_dataframe = pandas.DataFrame(data_dict)
# converted_dataframe.to_csv("converted_to_csv")
# print(converted_dataframe)
#
# lisr = [1,2,3,4]
#
# print(pandas.Series(lisr))

# Primary Fur Color

import pandas

data = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")

# print(data[data["Primary Fur Color"]=="Gray"].count())
# print(data[data["Primary Fur Color"]=="Cinnamon"].count())
# print(data[data["Primary Fur Color"]=="Black"].count())


grey_count = len(data[data["Primary Fur Color"]=="Gray"])
red_count = len(data[data["Primary Fur Color"]=="Cinnamon"])
black_count = len(data[data["Primary Fur Color"]=="Black"])
# print(grey["Primary Fur Color"].count())

color_dict = {
    "Fur color":["Gray","Cinnamon","Black"],
    "count":[grey_count,red_count,black_count]
}

print(color_dict)

squirrel_data = pandas.DataFrame(color_dict)
squirrel_data.to_csv("squirrel_count.csv")

# if data[data[["Primary Fur Color"] == 'red']]:
#     print(data["Primary Fur Color"].count())
