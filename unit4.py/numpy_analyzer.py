# Name: Your Name | Roll No: 001 | Unit: 4 | Question: 4.3
# NumPy Weather/Sales Matrix Analyzer
import numpy as np

np.random.seed(42)

# 1D array of 120 values -> (30 days x 4 stores) and (3 weeks x 10 days x 4 stores)
data = np.random.randint(10, 200, size=120).astype(float)
data[[5, 40, 77]] = -1                 # inject invalid readings
matrix = data.reshape(30, 4)
weekly = data.reshape(3, 10, 4)

print("Matrix shape :", matrix.shape)
print("Weekly shape :", weekly.shape)

# ---------- Replace invalid values with masked medians ----------
masked = np.ma.masked_less(matrix, 0)
col_medians = np.ma.median(masked, axis=0).filled(0)
clean = np.where(matrix < 0, col_medians, matrix)   # broadcasting the medians
print("Invalid values remaining:", int(np.sum(clean < 0)))

# ---------- Row-wise & column-wise statistics ----------
print("\nRow sums (first 5 days)  :", clean.sum(axis=1)[:5])
print("Column means (per store) :", clean.mean(axis=0).round(2))
print("Column std deviation     :", clean.std(axis=0).round(2))
print("Day with max sales (row) :", clean.sum(axis=1).argmax())
print("Store with max total     :", clean.sum(axis=0).argmax() + 1)

# ---------- Slicing ----------
week2 = weekly[1]                   # second week: 10 days x 4 stores
store3 = clean[:, 2]                # all days for store 3
print("\nWeek 2 shape:", week2.shape, "| Store 3 first 5 days:", store3[:5])

# ---------- Boolean indexing: outliers above 90th percentile ----------
p90 = np.percentile(clean, 90)
outliers = clean[clean > p90]
print(f"\n90th percentile: {p90:.2f} | Outliers count: {outliers.size}")

# ---------- Broadcasting: percentage share and tax ----------
share_pct = clean / clean.sum(axis=1, keepdims=True) * 100   # each store's share per day
with_tax = clean * 1.18                                      # 18% tax on every value
print("Share % (day 1)  :", share_pct[0].round(2))
print("With tax (day 1) :", with_tax[0].round(2))

# ---------- Save results ----------
np.save("sales_matrix.npy", clean)
np.savetxt("sales_matrix.csv", clean, delimiter=",", fmt="%.2f")
print("\nSaved sales_matrix.npy and sales_matrix.csv")