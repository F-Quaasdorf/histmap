import cartopy.crs as ccrs
import matplotlib.pyplot as plt
import cartopy.feature as cfeature

proj = ccrs.PlateCarree() # EuroPP()  
ax = plt.axes(projection=proj)
#ax.coastlines()
ax.set_extent([1, 20, 45, 56], crs=proj)

ax.coastlines(linewidth=0.1)
ax.add_feature(cfeature.RIVERS, linewidth=0.5, color="lightblue")
ax.add_feature(cfeature.LAKES, alpha=0.5, color="lightblue")
ax.add_feature(cfeature.OCEAN, color="lightblue")

# Stadtname, Longitude, Landitude
cities = {"Wien": [16.3738, 48.2082],
          "Berlin": [13.4050, 52.5200],
          "Dresden": [13.7383, 51.0508],
          "Mainz": [8.2788, 49.9841],
          "Trier": [6.6393, 49.7556],
          "Bonn": [7.0952, 50.7341],
          "Mannheim": [8.4669, 49.4888],
          "Prag": [14.4207, 50.0880],
          "München": [11.5752, 48.1372],
          "Hannover": [9.7330, 52.3702],
          "Regensburg": [12.0955, 49.0150],
          "Wetzlar": [8.5049, 50.5610]}

for city in cities:
    plt.plot(cities.get(city)[0], cities.get(city)[1], marker="o", markersize=2, color="red")
    plt.text(cities.get(city)[0]+0.1, cities.get(city)[1]+0.1, city, fontsize=6)

plt.show()