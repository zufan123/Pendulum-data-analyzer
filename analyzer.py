import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from tkinter import Tk
from tkinter.filedialog import askopenfilename
import os

# 隐藏 tkinter 主窗口
Tk().withdraw()

# 弹出文件选择窗口
file_path = askopenfilename(
    title="Select a CSV file",
    filetypes=[("CSV files", "*.csv")]
)

if not file_path:
    print("No file selected.")
    exit()

# 读 CSV 数据
data = pd.read_csv(file_path)

# 提取数据列
length = data["length"]
period = data["period"]

# 计算重力加速度 g
g = 4 * np.pi**2 * length / period**2

# 计算平均值和标准差
g_mean = np.mean(g)
g_std = np.std(g)

print("Selected file:", file_path)
print("\nCalculated g values:")
print(g.round(3))

print(f"\nMean g = {g_mean:.3f} m/s^2")
print(f"Standard deviation = {g_std:.3f} m/s^2")

# 画图
plt.scatter(length, period)
plt.xlabel("Length (m)")
plt.ylabel("Period (s)")
plt.title("Pendulum Experiment")
plt.grid(True)

# 根据原文件名自动生成图片名
base_name = os.path.splitext(os.path.basename(file_path))[0]
plot_name = f"{base_name}_plot.png"

plt.savefig(plot_name)
plt.show()

print(f"\nPlot saved as: {plot_name}")