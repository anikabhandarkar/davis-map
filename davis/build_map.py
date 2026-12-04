import folium

fig = folium.Figure(width=800, height=600)
m = folium.Map(location=[38.5434, -121.7413], zoom_start=16, tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}", attr="Tiles &copy; Esri", width=800, height=600)
fig.add_child(m)

restaurants = [
    ("Philz Coffee", "521 2nd St", [38.5434, -121.7413]),
    ("Burgers and Brew", "403 3rd St", [38.5445, -121.7435]),
    ("Sophia's Thai Kitchen", "129 E St", [38.5429, -121.7417]),
]
for name, addr, loc in restaurants:
    folium.Marker(loc, popup=f"{name}<br>{addr}", tooltip=name).add_to(m)

fig.save("map.html")
