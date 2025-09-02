import matplotlib.pyplot as plt

age_groups = ["0–20 Years", "21–64 Years", "65+ Years"]
population_mn = [512, 807, 98]
percentages = [36.1, 57.0, 6.9]
colors = ['#ffe500', '#009fe3', '#f70d8a']

plt.figure(figsize=(10, 7))
bars = plt.bar(age_groups, population_mn, color=colors, edgecolor='black')

for bar, pct, pop in zip(bars, percentages, population_mn):
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2,
             height + 40,
             f"{pop} Mn\n({pct}%)",
             ha='center', va='bottom',
             fontsize=12, fontweight='bold', color='black')

plt.title("India's Population Distribution by Age in 2022", fontsize=14, weight='bold', pad=30)
plt.ylabel("Population (in Millions)", fontsize=12, labelpad=15)
plt.xlabel("Age Groups", fontsize=14)
plt.xticks(fontsize=12)
plt.yticks(fontsize=12)
plt.ylim(0, 950)  


plt.grid(axis='y', linestyle='--', alpha=0.5)

plt.text(2.5, 880, "Total Population: 1.42 Billion", fontsize=12, ha='right', style='italic')
plt.text(2.5, -80, "Source: UN Population Prospects 2022\nDesigned by Ayush Raj", fontsize=8, ha='right', style='italic')

plt.tight_layout()
plt.show()
