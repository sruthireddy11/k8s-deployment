from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Kubernetes!"

@app.route("/demo")
def demo():
    return "This is the /demo page"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)

