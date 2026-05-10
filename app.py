from flask import Flask, request, jsonify

app = Flask(__name__)

# Conversion factors (base unit: meter for length, kilogram for mass, newton for force)
conversion_table = {
    "length": {
        "meter": 1.0,
        "centimeter": 100.0,
        "millimeter": 1000.0,
        "inch": 39.3701,
        "foot": 3.28084
    },
    "mass": {
        "kilogram": 1.0,
        "gram": 1000.0,
        "pound": 2.20462,
        "ounce": 35.274
    },
    "force": {
        "newton": 1.0,
        "kilonewton": 0.001,
        "pound_force": 0.224809
    }
}

@app.route("/")
def home():
    return "Mechanical Unit Converter API is running!"

@app.route("/convert", methods=["GET"])
def convert():
    category = request.args.get("category")   # e.g. "length"
    value = float(request.args.get("value"))  # e.g. 10
    from_unit = request.args.get("from")      # e.g. "meter"
    to_unit = request.args.get("to")          # e.g. "foot"

    if category not in conversion_table:
        return jsonify({"error": "Invalid category"}), 400
    if from_unit not in conversion_table[category] or to_unit not in conversion_table[category]:
        return jsonify({"error": "Invalid units"}), 400

    # Convert to base unit, then to target unit
    base_value = value / conversion_table[category][from_unit]
    converted_value = base_value * conversion_table[category][to_unit]

    return jsonify({
        "category": category,
        "input": f"{value} {from_unit}",
        "output": f"{converted_value:.4f} {to_unit}"
    })

if __name__ == "__main__":
    app.run(debug=True)
