"""
Choropleth Map - Population Density in Bulawayo, Zimbabwe
===========================================================
This script creates a choropleth map showing population density by suburb,
with clinic markers overlaid. Uses Folium and GeoPandas.

Installation:
    pip install folium geopandas

Usage:
    python choropleth_map.py

Output:
    bulawayo_pop_density_choropleth.html - Interactive choropleth map
"""

import folium
import geopandas as gpd
import json


def create_choropleth_map():
    """Create a choropleth map of population density with clinic markers"""
    
    # Load clinic data
    with open('bulawayo_clinics.json', 'r') as f:
        clinics = json.load(f)
    
    # Load suburb GeoJSON data
    with open('bulawayo_suburbs.geojson', 'r') as f:
        suburb_geojson = json.load(f)
    
    # Convert to GeoDataFrame
    gdf = gpd.GeoDataFrame.from_features(suburb_geojson['features'])
    
    # Set CRS (Coordinate Reference System)
    gdf = gdf.set_crs('EPSG:4326')
    
    # Bulawayo centroid coordinates
    bulawayo_center = [-20.15, 28.58]
    
    # Create base map
    m = folium.Map(
        location=bulawayo_center,
        zoom_start=11,
        tiles='OpenStreetMap'
    )
    
    # Add title
    title_html = '''
    <div style="position: fixed; 
                top: 10px; left: 50px; width: 400px; height: auto;
                border:2px solid grey; z-index:9999; font-size:14px;
                background-color:white; padding: 10px; border-radius: 5px;">
        <b>Population Density & Clinics in Bulawayo</b><br>
        <small>Suburb population density (per km²) with clinic locations</small>
    </div>
    '''
    m.get_root().html.add_child(folium.Element(title_html))
    
    # Create choropleth layer
    choropleth = folium.Choropleth(
        geo_data=gdf,
        name='Population Density',
        data=gdf,
        columns=['suburb', 'pop_density'],
        key_on='feature.properties.suburb',
        fill_color='YlOrRd',
        fill_opacity=0.7,
        line_opacity=0.5,
        line_weight=2,
        legend_name='Population Density (per km²)',
        highlight=True
    ).add_to(m)
    
    # Add suburb labels to the map
    for idx, row in gdf.iterrows():
        # Get centroid of the polygon for label placement
        centroid = row.geometry.centroid
        
        # Create label content
        label_content = f"""
        <div style="
            background-color: white;
            border: 1px solid gray;
            padding: 3px 6px;
            font-size: 10px;
            border-radius: 3px;
            text-align: center;
        ">
            <b>{row['suburb']}</b><br>
            Pop: {row['population']:,}<br>
            Density: {row['pop_density']}/km²
        </div>
        """
        
        folium.Marker(
            location=[centroid.y, centroid.x],
            icon=folium.DivIcon(html=label_content)
        ).add_to(m)
    
    # Add clinic markers with different styling
    public_icon = folium.Icon(color='blue', icon='plus-sign', prefix='glyphicon')
    private_icon = folium.Icon(color='red', icon='star', prefix='glyphicon')
    
    # Create a feature group for clinics
    clinics_layer = folium.FeatureGroup(name='Clinics')
    
    for clinic in clinics:
        # Choose icon based on clinic type
        if clinic['type'] == 'Public Clinic':
            icon = public_icon
        else:
            icon = private_icon
        
        # Create popup content
        popup_content = f"""
        <div style="width: 220px;">
            <h5>{clinic['name']}</h5>
            <b>Type:</b> {clinic['type']}<br>
            <b>Address:</b> {clinic['address']}<br>
            <b>Suburb:</b> {clinic['suburb']}<br>
            <b>Services:</b> {', '.join(clinic['services'])}<br>
            <b>Status:</b> {clinic['status']}
        </div>
        """
        
        folium.Marker(
            location=[clinic['latitude'], clinic['longitude']],
            popup=folium.Popup(popup_content, max_width=280),
            tooltip=f"{clinic['name']} ({clinic['type']})",
            icon=icon
        ).add_to(clinics_layer)
    
    clinics_layer.add_to(m)
    
    # Add layer control
    folium.LayerControl().add_to(m)
    
    # Add legend
    legend_html = '''
    <div style="position: fixed; 
                bottom: 50px; right: 50px; width: 200px; height: auto;
                border:2px solid grey; z-index:9999; font-size:12px;
                background-color:white; padding: 10px; border-radius: 5px;">
        <b>Legend</b><br>
        <b>Population Density:</b><br>
        <span style="background-color: #ffffcc; padding: 2px 5px;">Low</span><br>
        <span style="background-color: #fed976; padding: 2px 5px;">Medium-Low</span><br>
        <span style="background-color: #feb24c; padding: 2px 5px;">Medium</span><br>
        <span style="background-color: #fd8d3c; padding: 2px 5px;">Medium-High</span><br>
        <span style="background-color: #f03b20; padding: 2px 5px;">High</span><br>
        <span style="background-color: #bd0026; padding: 2px 5px;">Very High</span><br>
        <hr>
        <b>Clinics:</b><br>
        <span style="color: blue;">●</span> Public Clinic<br>
        <span style="color: red;">●</span> Private Clinic
    </div>
    '''
    m.get_root().html.add_child(folium.Element(legend_html))
    
    # Save map to HTML file
    output_file = 'bulawayo_pop_density_choropleth.html'
    m.save(output_file)
    print(f"Choropleth map saved to {output_file}")
    print(f"Total suburbs mapped: {len(gdf)}")
    print(f"Total clinics mapped: {len(clinics)}")
    
    return m


if __name__ == '__main__':
    create_choropleth_map()
