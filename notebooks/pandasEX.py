import pandas as pd

df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'score': [85, 90, 95]
})
adolts = df[df['Age'] >= 28]
print(adolts)

df2= pd.DataFrame({"team": ["A","A","B","B"], "score": [88,92, 95, 80]})

print(df2.groupby("team").agg(
    avg_score=('score', 'mean'),
    max_score=('score', 'max')
))