from flask import Flask, render_template, request, Request

app = Flask(__name__)

@app.route("/", methods=[ 'GET', 'POST'])
def home():
    vNome = "Visitante"
    if request.method == "POST":
        vNome = request.form.get('txtNome')
    return render_template('Index.html', nome = vNome)

if __name__ == '__main__':
    app.run(debug=True)