import matplotlib.pyplot as plt
import pandas as pd
import os

# 1. Dynamically locate the project folders safely
current_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(current_dir, "..", "data", "bin_log.csv")
output_path = os.path.join(current_dir, "..", "outputs", "dashboard.png")

# 2. Load the data log file
df = pd.read_csv(csv_path)

# 3. Render the timeline visualization
plt.figure(figsize=(10, 5))
plt.plot(df["Timestamp"], df["Fill Percentage"], marker="o", color="b", linestyle="-")

# 4. Apply clean text labels and graph grid
plt.title("Smart Waste Management System - Fill Level Over Time")
plt.xlabel("Timestamp")
plt.ylabel("Fill Percentage (%)")
plt.xticks(rotation=45)
plt.grid(True)

# 5. Fix padding bounds and save the final png image
plt.tight_layout()
plt.savefig(output_path)
print("Dashboard created successfully saved to outputs/dashboard.png")

# 6. Open the window UI display
plt.show()