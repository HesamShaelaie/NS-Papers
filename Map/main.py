import matplotlib.pyplot as plt
from mpl_toolkits.basemap import Basemap

# === Step 1: Paper counts per country (from your 51 papers) ===
country_counts = {
    "China": 36,
    "United States": 6,
    "Germany": 3,      # includes Switzerland collaborations (ETH Zurich etc.)
    "Sweden": 2,
    "United Kingdom": 1,
    "Netherlands": 1,
    "India": 1,
    "Italy": 1,
    "Slovakia": 1,
    "Australia": 1
}

# === Step 2: Approximate coordinates for each country ===
coords = {
    "China": (105, 35),
    "United States": (-98, 39),
    "Germany": (10, 51),
    "Sweden": (15, 62),
    "United Kingdom": (-2, 55),
    "Netherlands": (5, 52),
    "India": (78, 22),
    "Italy": (12, 42),
    "Slovakia": (19.5, 48.7),
    "Australia": (133, -25)
}

# === Step 3: Setup Basemap ===
plt.figure(figsize=(14, 9))
m = Basemap(projection="robin", lon_0=0, resolution="c")

m.drawcoastlines(linewidth=0.5)
m.drawcountries(linewidth=0.5)
m.fillcontinents(color="lightgray", lake_color="lightblue")
m.drawmapboundary(fill_color="lightblue")

# === Step 4: Plot markers scaled by paper counts ===
for country, count in country_counts.items():
    if country in coords:
        lon, lat = coords[country]
        x, y = m(lon, lat)
        # Circle size scaled to number of papers
        m.plot(x, y, "o", markersize=5 + count*1.2, color="red", alpha=0.7)
        # Label inside the circle
        plt.text(x, y, str(count), fontsize=9, ha="center", va="center",
                 color="white", fontweight="bold")
    else:
        print(f"⚠️ Missing coordinates for: {country}")

plt.title("Origins of Railway RL Papers (51 Papers)", fontsize=16, fontweight="bold")

# === Step 5: Save Map ===
plt.savefig("papers_origin_map.png", dpi=300, bbox_inches="tight")
plt.close()
