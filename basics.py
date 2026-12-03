import pandas as pd
df = pd.DataFrame({"name": ["A", "B", "C"], "score": [70, 85, 90]})
print(df)
print(df["score"].mean())