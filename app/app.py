from flask import Flask, render_template, jsonify
import logging
import os

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)

VERSION = os.getenv("APP_VERSION", "v1.0.0")

solar_farms = [
    {
        "name": "Coimbatore Solar Park",
        "generation": 480,
        "target": 500,
        "status": "Operational"
    },
    {
        "name": "Madurai Solar Park",
        "generation": 210,
        "target": 350,
        "status": "Warning"
    },
    {
        "name": "Tirunelveli Solar Park",
        "generation": 0,
        "target": 400,
        "status": "Offline"
    }
]


@app.route("/")
def dashboard():

    total_generation = sum(
        farm["generation"] for farm in solar_farms
    )

    offline_count = sum(
        farm["status"] == "Offline"
        for farm in solar_farms
    )

    app.logger.info("Dashboard accessed")

    return render_template(
        "index.html",
        farms=solar_farms,
        total_generation=total_generation,
        total_facilities=len(solar_farms),
        offline_count=offline_count,
        version=VERSION
    )


@app.route("/health")
def health():

    if os.getenv("SIMULATE_FAILURE") == "true":
        app.logger.error("Simulated application failure")
        return jsonify({"status": "unhealthy"}), 503

    return jsonify({
        "status": "healthy",
        "version": VERSION
    }), 200


@app.route("/api/facilities")
def facilities():
    return jsonify(solar_farms)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )