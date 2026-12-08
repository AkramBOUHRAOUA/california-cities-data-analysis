import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter

def exo1():
    df_lat_long = pd.read_csv('cal_cities_lat_long.csv')
    df_pop = pd.read_csv('cal_populations_city.csv')
    return df_lat_long, df_pop

def exo2():
    df_lat_long, df_pop = exo1()
    
    print("Lat/Long File:\n", df_lat_long.isnull().sum())
    print("\nPopulation File:\n", df_pop.isnull().sum())
    
    df_lat_long_clean = df_lat_long.dropna()
    df_pop_clean = df_pop.dropna()
    return df_lat_long_clean, df_pop_clean

def exo3():
    df_lat_long, df_pop = exo2()
    merged = pd.merge(df_pop, df_lat_long, left_on='City', right_on='Name', how='inner')
    return merged

def exo4():
    merged = exo3()
    county_counts = Counter(merged['County'])
    top_5 = county_counts.most_common(5)
    return top_5, county_counts

def exo5():
    _, county_counts = exo4()
    
    top_10 = county_counts.most_common(10)
    labels = [item[0] for item in top_10]
    sizes = [item[1] for item in top_10]
    
    other_size = sum(count for county, count in county_counts.items() if county not in labels)
    if other_size > 0:
        labels.append('Other')
        sizes.append(other_size)
    
    plt.figure(figsize=(10, 8))
    plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
    plt.title('Proportion of Cities per County')
    plt.savefig('exo5_pie.png')
    plt.close()
    return "Pie chart saved as 'exo5_pie.png'"

def exo6():
    merged = exo3()
    merged['Incorportation_date'] = pd.to_numeric(merged['Incorportation_date'], errors='coerce')
    
    plt.figure(figsize=(10, 6))
    merged['Incorportation_date'].hist(bins=30, edgecolor='black', color='skyblue')
    plt.title('Distribution of Incorporation Dates')
    plt.xlabel('Year')
    plt.ylabel('Frequency')
    plt.savefig('exo6_hist.png')
    plt.close()
    return "Histogram saved as 'exo6_hist.png'"

def exo7():
    merged = exo3()
    
    plt.figure(figsize=(8, 6))
    plt.scatter(merged['pop_april_2000'], merged['pop_april_2010'], alpha=0.6, color='purple')
    plt.title('Population 2000 vs Population 2010')
    plt.xlabel('Population 2000')
    plt.ylabel('Population 2010')
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.savefig('exo7_scatter.png')
    plt.close()
    return "Scatter plot saved as 'exo7_scatter.png'"

def exo8():
    merged = exo3()
    years = ['pop_april_1980', 'pop_april_1990', 'pop_april_2000', 'pop_april_2010']
    
    merged['total_pop'] = merged[years].sum(axis=1)
    top_10 = merged.nlargest(10, 'total_pop')
    
    plt.figure(figsize=(12, 8))
    x_years = [1980, 1990, 2000, 2010]
    
    for _, row in top_10.iterrows():
        y_pops = [row[y] for y in years]
        plt.plot(x_years, y_pops, marker='o', label=row['City'])
        
    plt.title('Population Evolution for Top 10 Cities (1980-2010)')
    plt.xlabel('Year')
    plt.ylabel('Population')
    plt.xticks(x_years)
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig('exo8_line.png')
    plt.close()
    return "Line plot saved as 'exo8_line.png'"

def exo9():
    merged = exo3()
    
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    ax.scatter(merged['pop_april_1990'], merged['pop_april_2000'], merged['pop_april_2010'], c='teal', alpha=0.6)
    
    ax.set_xlabel('Population 1990')
    ax.set_ylabel('Population 2000')
    ax.set_zlabel('Population 2010')
    plt.title('3D Scatter: Populations in 1990, 2000, 2010')
    plt.savefig('exo9_3d.png')
    plt.close()
    
    assumption = "Assumption: The 3D scatter plot demonstrates a strong linear relationship. This implies proportional growth—cities that were large in 1990 generally remained proportionally large in 2000 and 2010."
    return assumption

def exo10():
    merged = exo3()
    
    plt.figure(figsize=(10, 10))
    
    scatter = plt.scatter(merged['Longitude'], merged['Latitude'], 
                          c=merged['pop_april_2010'], 
                          cmap='viridis', alpha=0.6, edgecolors='w', linewidth=0.5)
                          
    plt.colorbar(scatter, label='Population 2010')
    
    top_5 = merged.nlargest(5, 'pop_april_2010')
    for _, row in top_5.iterrows():
        plt.annotate(row['City'], (row['Longitude'], row['Latitude']), 
                     textcoords="offset points", xytext=(0, 10), ha='center',
                     fontweight='bold', fontsize=11, color='red')
                     
    plt.xlabel('Longitude')
    plt.ylabel('Latitude')
    plt.title('California Cities Map (Sized by 2010 Population)')
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.savefig('exo10_map.png')
    plt.close()
    return "Map saved as 'exo10_map.png'"

if __name__ == "__main__":
    print("--- Running EXO 1-3: Load and Clean ---")
    df_merged = exo3()
    print(f"Data merged successfully. Final shape: {df_merged.shape}\n")
    
    print("--- Running EXO 4: Top 5 Counties ---")
    top_5_counties, _ = exo4()
    for rank, (county, count) in enumerate(top_5_counties, 1):
        print(f"{rank}. {county} County: {count} cities")
    print("\n--- Running EXO 5-10: Visualizations ---")
    print(exo5())
    print(exo6())
    print(exo7())
    print(exo8())
    print(exo9())
    print(exo10())