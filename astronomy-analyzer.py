import pandas as pd
# Stores stellar data into the dataset
data = pd.read_csv("stars.csv")

# Gives distinct lists from dataset
name = data["star name"]
distance = data["  distance (ly)"]
luminostiy = data["  luminostiy (3.828*10^26 w)"]
temperature = data["  temperature (K)"]

# Prints out stellar data
def loadData():
    print(data)

# Runs investigations on dataset and tracks information using dataset and lists
def analyzeData(data):
    print("Number of stars:", len(data))
    print("Average temperature:", data["  temperature (K)"].mean(), "K")
    print("Hottest star:", name[data["  temperature (K)"].idxmax()])
    print("Coldest star:", name[data["  temperature (K)"].idxmin()])

# Loads data and records information of stellar objects
def main():
    loadData()
    analyzeData(data)

main()