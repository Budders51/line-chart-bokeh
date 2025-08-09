import re
import pandas as pd
from bokeh.plotting import figure, show
from bokeh.models import DatetimeTickFormatter

# open file
with open("soal_chart_bokeh.txt", "r") as f:
    lines = f.readlines()

timestamps = []
speeds = []

current_time = None
for line in lines:
    # cari timestamp
    ts_match = re.match(r"Timestamp:\s+(.*)", line)
    if ts_match:
        current_time = pd.to_datetime(ts_match.group(1))

    # cari baris total sender
    sender_match = re.search(r"\[\s*\d+]\s+0\.00-10\.00\s+sec\s+.+?\s+([\d.]+)\s+Mbits/sec\s+.*sender", line)
    if sender_match and current_time:
        speed = float(sender_match.group(1))
        timestamps.append(current_time)
        speeds.append(speed)

# buat dataframe
df = pd.DataFrame({"DATE TIME": timestamps, "Speed": speeds})
df = df.groupby(df["DATE TIME"].dt.floor("h"), as_index=False).mean()

# plot Bokeh
p = figure(
    title="Testing Jaringan",
    x_axis_type="datetime",
    x_axis_label="DATE TIME",
    y_axis_label="Speed (Mbps)",
    width=1000,
    height=400
)

# format datetime
p.xaxis.formatter = DatetimeTickFormatter(
    hours="%m-%d-%Y %H:%M",
    days="%m-%d-%Y",
    months="%m-%d-%Y",
    years="%m-%d-%Y",
)

p.line(df["DATE TIME"], df["Speed"], line_width=2)

# tampilkan hasil
show(p)