from flask import Flask
from flask_cors import CORS
from config import FLASK_PORT, DEBUG
from routes.sorting import sorting_bp
from routes.pathfinding import pathfinding_bp
from routes.structures import structures_bp
from routes.meta import meta_bp

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

app.register_blueprint(sorting_bp)
app.register_blueprint(pathfinding_bp)
app.register_blueprint(structures_bp)
app.register_blueprint(meta_bp)


@app.route("/api/health")
def health():
    return {"ok": True, "status": "running"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=FLASK_PORT, debug=DEBUG)
