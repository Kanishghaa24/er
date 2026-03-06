
import folium

# Map center (example city)
traffic_map = folium.Map(location=[13.0827, 80.2707], zoom_start=13)

# Traffic signals
signals = {
    "Signal A": [13.0827, 80.2707],
    "Signal B": [13.0870, 80.2785],
    "Signal C": [13.0900, 80.2850],
    "Signal D": [13.0950, 80.2900]
}

# Add signals to map
for name, coord in signals.items():
    folium.Marker(
        location=coord,
        popup=name + " 🚦",
        icon=folium.Icon(color="red")
    ).add_to(traffic_map)

# Ambulance route
route = [
    [13.0827, 80.2707],
    [13.0870, 80.2785],
    [13.0900, 80.2850]
]

folium.PolyLine(
    route,
    color="green",
    weight=6,
    tooltip="Ambulance Green Corridor"
).add_to(traffic_map)

# Ambulance marker
folium.Marker(
    location=[13.0827, 80.2707],
    popup="Ambulance 🚑",
    icon=folium.Icon(color="blue")
).add_to(traffic_map)

traffic_map.save("traffic_map.html")

print("Traffic Map Generated: traffic_map.html")