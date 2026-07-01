from flask import Flask, render_template, request, jsonify
import os
import logging
from services.local_search import search_schemes, get_full_details

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "stage1_local_secret_12345")

@app.route('/')
def index():
    """
    Render the minimalist Stage 1 local scheme viewer.
    """
    return render_template('index.html')

@app.route('/api/search', methods=['POST'])

def search():
    """
    Local-only search endpoint.
    """
    try:
        data = request.json
        query = data.get("query", "").strip()
        
        if not query:
            return jsonify({"results": []})

        logger.info(f"Local Search Query: {query}")
        results = search_schemes(query)
        
        return jsonify({
            "status": "success",
            "results": results
        })

    except Exception as e:
        logger.error(f"Search API Error: {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/api/details', methods=['POST'])
def details():
    """
    Fetch full detail object for a specific scheme name.
    """
    try:
        data = request.json
        scheme_name = data.get("scheme_name", "").strip()
        
        if not scheme_name:
            return jsonify({"error": "Scheme name is required"}), 400

        details_data = get_full_details(scheme_name)
        
        if details_data:
            # Ensure robustness: guarantee 'exclusions' is a list
            if "exclusions" not in details_data or not details_data["exclusions"]:
                details_data["exclusions"] = []
            elif isinstance(details_data["exclusions"], str):
                details_data["exclusions"] = [details_data["exclusions"]]
                
            # Filter out empty strings from exclusions in the backend
            details_data["exclusions"] = [e for e in details_data["exclusions"] if e and str(e).strip()]

            return jsonify({
                "status": "success",
                "details": details_data
            })
        else:
            return jsonify({"error": "Scheme not found"}), 404

    except Exception as e:
        logger.error(f"Details API Error: {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route('/recommend', methods=['POST'])
def recommend():
    """
    Handle profile form submission and return filtered schemes.
    """
    try:
        data = request.form
        # Extract fields
        name = data.get("name", "")
        age = data.get("age", "")
        gender = data.get("gender", "")
        occupation = data.get("occupation", "")
        income = data.get("income", "")
        
        # Simple heuristic: Use occupation and gender to find schemes
        query = f"{occupation} {gender} schemes"
        logger.info(f"Recommendation Query for {name}: {query}")
        
        # Get results using existing search logic
        results = search_schemes(query)
        
        message = f"Profile saved for {name}. Found {len(results)} recommended schemes."
        return render_template("results.html", recommendations=results, message=message)

    except Exception as e:
        logger.error(f"Recommend API Error: {e}")
        return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
