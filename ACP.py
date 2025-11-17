import pandas as pd
import matplotlib.pyplot as plt

# JULY DATA FRAME
july_data = {
    "Day": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
    "New Births": [12, 15, 11, 9, 1, 9, 21]
}

july_df = pd.DataFrame(july_data)
print(july_df)

# Bar Plot for July
plt.figure(figsize=(8, 5))
plt.bar(july_df["Day"], july_df["New Births"], 
        color="lightblue",       
        width=0.6,               
        edgecolor="black")       
plt.title("Birth Rate in July")
plt.xlabel("Day")
plt.ylabel("New Births")
plt.show()

# AUGUST DATA FRAME
august_data = {
    "Day": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
    "New Births": [17, 5, 2, 11, 1, 8, 29]
}

august_df = pd.DataFrame(august_data)
print(august_df)

# Bar Plot for August
plt.figure(figsize=(8, 5))
plt.bar(august_df["Day"], august_df["New Births"], 
        color="lightgreen", 
        width=0.6, 
        edgecolor="black")
plt.title("Birth Rate in August")
plt.xlabel("Day")
plt.ylabel("New Births")
plt.show()

# COMPARISON PLOT
import numpy as np

x = np.arange(len(july_df["Day"]))

plt.figure(figsize=(10, 6))
plt.bar(x - 0.2, july_df["New Births"], 
        width=0.4, 
        color="skyblue", 
        edgecolor="black",
        label="July")

plt.bar(x + 0.2, august_df["New Births"], 
        width=0.4, 
        color="lightgreen",
        edgecolor="black",
        label="August")

plt.xticks(x, july_df["Day"])
plt.title("Comparison of Birth Rates: July vs August")
plt.xlabel("Day")
plt.ylabel("New Births")
plt.legend()
plt.show()