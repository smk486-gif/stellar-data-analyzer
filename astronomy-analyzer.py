import pandas as pd
import matplotlib.pyplot as plt

# Stores stellar data into the dataset
data = pd.read_csv("stars.csv")

# Gives distinct lists from dataset
name = data["star_name"]
distance = data["distance_ly"]
luminostiy = data["solar_luminostiy"]
temperature = data["temperature_K"]

# Prints out stellar data
def loadData():
    print(data)

# Runs investigations on dataset and tracks information using dataset and lists
def analyzeData(data):
    tempStars = []
    print("Number of stars:", len(data))
    print("Average temperature:", data["temperature_K"].mean(), "K")
    print("Hottest star:", name[data["temperature_K"].idxmax()])
    print("Coldest star:", name[data["temperature_K"].idxmin()])

# Uses star data to create rankings
def rankData(data):
    print("Number of stars within 15 ly away:", len(data[data["distance_ly"]<15]))
    print("Top Five Brightest Stars:")
    print(data.sort_values("solar_luminostiy", ascending=False).head(5))
    print("Bottom Five Coldest Stars:")
    print(data.sort_values("temperature_K", ascending=True).head(5)) 
    


# Loads data and records information of stellar objects
def main():
    loadData()
    analyzeData(data)
    rankData(data)

main()