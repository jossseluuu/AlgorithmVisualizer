from config import FLASK_PORT, DEBUG

from flask import Flask, jsonify
from flask_cors import CORS

from routes.sorting import sorting_bp
from routes.pathfinding import pathfinding_bp
from routes.structures import structures_bp
from routes.searching import searching_bp
from routes.meta import meta_bp

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

app.register_blueprint(sorting_bp)
app.register_blueprint(pathfinding_bp)
app.register_blueprint(structures_bp)
app.register_blueprint(searching_bp)
app.register_blueprint(meta_bp)


@app.route("/api/health")
def health():
    return jsonify({"ok": True, "status": "running"})


@app.route("/")
def root():
    return jsonify({
        "name": "AlgorithmVisualizer API",
        "version": "1.0.0",
        "docs": "/api/algorithms",
        "endpoints": [
            "GET  /api/health",
            "GET  /api/algorithms",
            "POST /api/sorting/run",
            "POST /api/searching/run",
            "POST /api/pathfinding/run",
            "POST /api/structures/run",
        ],
    })


@app.errorhandler(404)
def not_found(e):
    return jsonify({"ok": False, "error": f"Endpoint not found: {e}"}), 404


@app.errorhandler(405)
def method_not_allowed(e):
    return jsonify({"ok": False, "error": "Method not allowed"}), 405


@app.errorhandler(500)
def internal_error(e):
    return jsonify({"ok": False, "error": "Internal server error"}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=FLASK_PORT, debug=DEBUG)