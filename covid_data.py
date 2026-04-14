import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv('country_wise_latest.csv')


print("Dataset Info:")
print(df.info())

print("\nFirst 5 rows:")
print(df.head())




df.columns = df.columns.str.replace(" ", "_")
df.columns = df.columns.str.replace("/", "_")


print("\nMissing Values:")
print(df.isnull().sum())


df = df.fillna(0)


top_confirmed = df.sort_values(by='Confirmed', ascending=False).head(10)

plt.figure()
plt.barh(top_confirmed['Country_Region'], top_confirmed['Confirmed'])
plt.title('Top 10 Countries by Confirmed Cases')
plt.xlabel('Confirmed Cases')
plt.ylabel('Country')
plt.gca().invert_yaxis()
plt.show()



top_deaths = df.sort_values(by='Deaths', ascending=False).head(10)

plt.figure()
plt.barh(top_deaths['Country_Region'], top_deaths['Deaths'])
plt.title('Top 10 Countries by Deaths')
plt.xlabel('Deaths')
plt.ylabel('Country')
plt.gca().invert_yaxis()
plt.show()



df['Recovery_Rate'] = (df['Recovered'] / df['Confirmed']) * 100

top_recovery = df.sort_values(by='Recovery_Rate', ascending=False).head(10)

plt.figure()
plt.barh(top_recovery['Country_Region'], top_recovery['Recovery_Rate'])
plt.title('Top 10 Countries by Recovery Rate')
plt.xlabel('Recovery Rate (%)')
plt.ylabel('Country')
plt.gca().invert_yaxis()
plt.show()



df['Death_Rate'] = (df['Deaths'] / df['Confirmed']) * 100

top_death_rate = df.sort_values(by='Death_Rate', ascending=False).head(10)

plt.figure()
plt.barh(top_death_rate['Country_Region'], top_death_rate['Death_Rate'])
plt.title('Top 10 Countries by Death Rate')
plt.xlabel('Death Rate (%)')
plt.ylabel('Country')
plt.gca().invert_yaxis()
plt.show()



region_data = df.groupby('WHO_Region')[['Confirmed', 'Deaths', 'Recovered']].sum()

print("\nRegion-wise Summary:")
print(region_data)

region_data.plot(kind='bar')
plt.title('Region-wise COVID-19 Analysis')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.show()



plt.figure()
sns.heatmap(df[['Confirmed', 'Deaths', 'Recovered', 'Active']].corr(), annot=True)
plt.title('Correlation Matrix')
plt.show()



top_growth = df.sort_values(by='1_week_%_increase', ascending=False).head(10)

plt.figure()
plt.barh(top_growth['Country_Region'], top_growth['1_week_%_increase'])
plt.title('Top 10 Countries by Weekly Growth %')
plt.xlabel('Growth %')
plt.ylabel('Country')
plt.gca().invert_yaxis()
plt.show()