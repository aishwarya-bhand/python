from flask import Flask, jsonify
import psutil

flask_app = Flask(__name__)

@flask_app.route("/")
def system_usage():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()

    return jsonify({
        "cpu_usage_percent": cpu,
        "total_memory_mb": round(memory.total / (1024*1024), 2),
        "used_memory_mb": round(memory.used / (1024*1024), 2),
        "memory_usage_percent": memory.percent
    })

if __name__ == "__main__":
    flask_app.run(debug=True)
