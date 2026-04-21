ip,timestamp,user_agent
192.168.1.1,2026-04-20 10:00:01,Mozilla/5.0
192.168.1.1,2026-04-20 10:00:02,Mozilla/5.0
192.168.1.1,2026-04-20 10:00:03,Mozilla/5.0
10.0.0.5,2026-04-20 10:05:10,
10.0.0.5,2026-04-20 10:05:11,
172.16.0.2,2026-04-20 10:10:00,Googlebot

#logs.csv



import pandas as pd

# Load data
df = pd.read_csv("logs.csv")

# Convert timestamp to datetime
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Sort by IP and time
df = df.sort_values(by=["ip", "timestamp"])

# Calculate time difference between requests per IP
df["time_diff"] = df.groupby("ip")["timestamp"].diff().dt.total_seconds()

# Count requests per IP
request_counts = df["ip"].value_counts()

# Function to classify bot
def is_bot(ip):
    count = request_counts[ip]
    avg_time = df[df["ip"] == ip]["time_diff"].mean()
    user_agent = df[df["ip"] == ip]["user_agent"].iloc[0]

    # Rules (heuristics)
    if count > 3:
        return True
    if avg_time is not None and avg_time < 2:
        return True
    if pd.isna(user_agent) or user_agent == "":
        return True
    if "bot" in str(user_agent).lower():
        return True

    return False

# Apply detection
df["is_bot"] = df["ip"].apply(is_bot)

print(df)