from flask import Flask
import os

app = Flask(name)

@app.route(”/”)
def home():
version = os.getenv(“APP_VERSION”, “v1.0”)
return f”Hello Students! Running Container Build: {version}”

if name == “main”:
app.run(host=“0.0.0.0”, port=5000)
