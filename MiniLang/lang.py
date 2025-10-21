from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/evaluate', methods=['POST'])
def evaluate():
    data = request.get_json()
    x = data.get("x", 0)
    y = data.get("y", 0)
    expr = data.get("expr", "")

    # prueba sin ANTLR: evalúa en Python
    try:
        resultado = eval(expr)
        x_mas_1 = x + 1
    except Exception as e:
        resultado = f"Error: {e}"
        x_mas_1 = "Error"

    return jsonify({"resultado": resultado, "x_mas_1": x_mas_1})

if __name__ == "_main_":
    print("Servidor iniciado en http://127.0.0.1:5000")
    app.run(debug=True)