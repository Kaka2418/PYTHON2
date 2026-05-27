from flask import Flask, render_template, request
from calculadora import calcular

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    # Pass an empty dictionary or template vars for GET or default state
    return calcular()

if __name__ == "__main__":
    app.run(debug=True)
