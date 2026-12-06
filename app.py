
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>DevOps CI/CD Final Project</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #f4f7fb;
                text-align: center;
                padding: 80px 20px;
            }
            .container {
                background: white;
                padding: 40px;
                border-radius: 12px;
                max-width: 650px;
                margin: auto;
            }
            h1 { color: #174a7e; }
            p { color: #444; }
            .success { color: green; font-weight: bold; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>DevOps CI/CD Final Project</h1>
            <h2>Automated Application Deployment</h2>
            <p>Individual DevOps Pipeline Assignment</p>
            <p>Student: Christian Tchito</p>
            <p class="success">Application is Running!</p>
            <p>Build | Test | Deploy | Verify</p>
        </div>
    </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify(status="healthy"), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
