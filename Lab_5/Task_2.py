#Task_1
import pandas as pd
battles=pd.read_csv("revolutionary_war.csv")
print(battles)
print(type(battles))

#Task_2
battles=pd.read_csv("revolutionary_war.csv", usecols=["Start Date","State"],index_col="Start Date",parse_dates=["Start Date"])
battles=battles.squeeze("columns")
print(battles)
print(type(battles))
print(type(battles.index))

#Task_3
top_3=battles.value_counts()
top_3=top_3[:3]

print(top_3)

#Task_4
shares = (battles.value_counts(normalize=True, dropna=False) * 100).round(2)
top_three_with_na = shares.reindex(list(top_3.index) + [float("nan")])

print(top_three_with_na)

total_percent_top_3 = top_three_with_na.iloc[:3].sum()
print(round(total_percent_top_3, 2))

#Task_5
war_periods = pd.cut(battles.index, bins=3).value_counts().sort_index()
print(war_periods)

print(war_periods.nlargest(1))