from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return {
        "application": "myapp-prod",
        "status": "running",
        "environment": "development"
    }

@app.route("/health")
def health():
    return {
        "status": "healthy"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)


print("Hello from testing branch")
