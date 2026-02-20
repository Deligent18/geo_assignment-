"""
Clinics Point Map - Bulawayo, Zimbabwe
=======================================
This script creates an interactive point map showing clinic locations in Bulawayo.
Uses Folium for mapping and data from bulawayo_clinics.json

Installation:
    pip install folium

Usage:
    python clinics_point_map.py

Output:
    bulawayo_clinics_points.html - Interactive map in HTML format
"""

import folium
import json


def create_clinics_point_map():
    """Create an interactive point map of clinics in Bulawayo"""
    
    # Load clinic data
    with open('bulawayo_clinics.json', 'r') as f:
        clinics = json.load(f)
    
    # Bulawayo centroid coordinates
    bulawayo_center = [-20.15, 28.58]
    
    # Create map centered on Bulawayo
    m = folium.Map(
        location=bulawayo_center,
        zoom_start=12,
        tiles='OpenStreetMap'
    )
    
    # Add title to the map
    title_html = '''
    <div style="position: fixed; 
                top: 10px; left: 50px; width: 350px; height: auto;
                border:2px solid grey; z-index:9999; font-size:14px;
                background-color:white; padding: 10px; border-radius: 5px;">
        <b>Clinics in Bulawayo, Zimbabwe</b><br>
        <span style="color: blue;">●</span> Public Clinic
        <span style="color: red;">●</span> Private Clinic
    </div>
    '''
    m.get_root().html.add_child(folium.Element(title_html))
    
    # Define custom icons for public and private clinics
    public_icon = folium.Icon(color='blue', icon='plus-sign', prefix='glyphicon')
    private_icon = folium.Icon(color='red', icon='star', prefix='glyphicon')
    
    # Add markers for each clinic
    for clinic in clinics:
        # Choose icon based on clinic type
        if clinic['type'] == 'Public Clinic':
            icon = public_icon
        else:
            icon = private_icon
        
        # Create popup content
        popup_content = f"""
        <div style="width: 200px;">
            <h5>{clinic['name']}</h5>
            <b>Type:</b> {clinic['type']}<br>
            <b>Address:</b> {clinic['address']}<br>
            <b>Suburb:</b> {clinic['suburb']}<br>
            <b>Services:</b> {', '.join(clinic['services'])}<br>
            <b>Status:</b> {clinic['status']}<br>
            <b>Coordinates:</b> ({clinic['latitude']}, {clinic['longitude']})
        </div>
        """
        
        # Add marker to map
        folium.Marker(
            location=[clinic['latitude'], clinic['longitude']],
            popup=folium.Popup(popup_content, max_width=250),
            tooltip=f"{clinic['name']} ({clinic['type']})",
            icon=icon
        ).add_to(m)
    
    # Add a legend
    legend_html = '''
    <div style="position: fixed; 
                bottom: 50px; right: 50px; width: 180px; height: auto;
                border:2px solid grey; z-index:9999; font-size:12px;
                background-color:white; padding: 10px; border-radius: 5px;">
        <b>Legend</b><br>
        <i class="fa fa-plus-sign" style="color:blue"></i> Public Clinic<br>
        <i class="fa fa-star" style="color:red"></i> Private Clinic
    </div>
    '''
    m.get_root().html.add_child(folium.Element(legend_html))
    
    # Save map to HTML file
    output_file = 'bulawayo_clinics_points.html'
    m.save(output_file)
    print(f"Map saved to {output_file}")
    print(f"Total clinics mapped: {len(clinics)}")
    
    return m


if __name__ == '__main__':
    create_clinics_point_map()
