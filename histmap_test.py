import cartopy.crs as ccrs
import matplotlib.pyplot as plt

proj = ccrs.PlateCarree()
ax = plt.axes(projection=proj)
ax.coastlines()
ax.set_extent([1, 20, 45, 56], crs=proj)

wien_lon = 16.3738
wien_lat = 48.2082

berlin_lon = 13.4050
berlin_lat = 52.5200

dresden_lon = 13.7383
dresden_lat = 51.0508

plt.plot(dresden_lon, dresden_lat, "ro")

plt.plot([wien_lon, berlin_lon], [wien_lat, berlin_lat], 
         color="red", linewidth=1, marker="o", transform=proj)

plt.text(wien_lon, wien_lat, "Wien", transform=proj)
plt.text(berlin_lon, berlin_lat, "Berlin", transform=proj)
plt.text(dresden_lon, dresden_lat, "Dresden", transform=proj)

plt.show()