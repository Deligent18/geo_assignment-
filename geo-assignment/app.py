from flask import Flask, jsonify, request
import json

app = Flask(__name__)

# Raw data example (in practice, load from DB/API)
raw_clinics = [
    {"name": "Mpilo Central Hospital Outpatient Clinic", "address": "Mpilo Central Hospital, Harare Road", "type": "public", "services": "Outpatient, Immunizations"},
    {"name": "United Bulawayo Hospitals Clinic", "address": "United Bulawayo Hospitals, 13th Avenue", "type": "public", "services": "Emergency, Outpatient"},
    {"name": "Nkulumane Clinic", "address": "Nkulumane Township, Phase 3", "type": "public", "services": "Primary Care, Family Planning"},
    {"name": "Pelandaba Clinic", "address": "Pelandaba West", "type": "public", "services": "Immunizations, Antenatal"},
    {"name": "Mzilikazi Clinic", "address": "Mzilikazi Complex", "type": "public", "services": "Outpatient, Hiv/Aids"},
    {"name": "Entumbane Clinic", "address": "Entumbane Township", "type": "public", "services": "Primary Care, Tb"},
    {"name": "Cowdray Park Clinic", "address": "Cowdray Park", "type": "public", "services": "Family Planning, Child Health"},
    {"name": "Ren-Thomas Clinic", "address": "Ren-Thomas Medical Centre", "type": "private", "services": "General Practice, Lab Services"}
]


def normalize_clinic_data(raw_data):
    """Normalization function: Standardize fields, geocode (simulated), add ID."""
    normalized = []
    suburb_mapping = {
        "Mpilo": "Iminyela",
        "Nkulumane": "Nkulumane",
        "Pelandaba": "Pelandaba",
        "Mzilikazi": "Mzilikazi",
        "Entumbane": "Entumbane",
        "Cowdray": "Cowdray Park",
        "Ren-Thomas": "Sunridge"
    }
    
    for i, item in enumerate(raw_data):
        normalized.append({
            "id": f"cli{i+1:03d}",
            "name": item["name"].title().strip(),
            "type": "Public Clinic" if item["type"] == "public" else "Private Clinic",
            "address": item["address"].title() + ", Bulawayo",
            "suburb": suburb_mapping.get(item["name"].split()[0], "Unknown"),
            "latitude": -20.15 + (i * 0.005),
            "longitude": 28.58 + (i * 0.003),
            "services": [s.strip().title() for s in item["services"].split(",")],
            "status": "operational"
        })
    return normalized


@app.route('/api/clinics')
def get_clinics():
    """GET endpoint to retrieve clinics in Bulawayo"""
    city = request.args.get('city', 'Bulawayo')
    if city.lower() != 'bulawayo':
        return jsonify({"error": "City not supported"}), 400
    
    data = normalize_clinic_data(raw_clinics)
    return jsonify(data)


@app.route('/api/clinics/<clinic_id>')
def get_clinic_by_id(clinic_id):
    """GET endpoint to retrieve a specific clinic by ID"""
    city = request.args.get('city', 'Bulawayo')
    if city.lower() != 'bulawayo':
        return jsonify({"error": "City not supported"}), 400
    
    data = normalize_clinic_data(raw_clinics)
    clinic = next((c for c in data if c["id"] == clinic_id), None)
    
    if clinic is None:
        return jsonify({"error": "Clinic not found"}), 404
    
    return jsonify(clinic)


@app.route('/api/clinics/suburb/<suburb_name>')
def get_clinics_by_suburb(suburb_name):
    """GET endpoint to retrieve clinics in a specific suburb"""
    city = request.args.get('city', 'Bulawayo')
    if city.lower() != 'bulawayo':
        return jsonify({"error": "City not supported"}), 400
    
    data = normalize_clinic_data(raw_clinics)
    clinics = [c for c in data if c["suburb"].lower() == suburb_name.lower()]
    
    return jsonify(clinics)


if __name__ == '__main__':
    app.run(debug=True)
