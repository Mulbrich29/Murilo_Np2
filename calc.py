from flask import Flask, render_template, request, jsonify, send_file
import csv
import io

app = Flask(__name__)

# Fatores de emissão (kg CO2e por unidade)
FATORES = {
    'Carro (gasolina) - kg CO2e/km': 0.192,
    'Carro (diesel) - kg CO2e/km': 0.171,
    'Eletricidade - kg CO2e/kWh (média)': 0.475,
    'Voo (curta distância) - kg CO2e/km': 0.155,
    'Voo (longa distância) - kg CO2e/km': 0.110,
    'Transporte público - kg CO2e/km': 0.045,
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/calculadora')
def calculadora():
    return render_template('calculadora.html', fatores=FATORES)

@app.route('/calcular', methods=['POST'])
def calcular():
    data = request.get_json()
    try:
        atividade = data['atividade']
        quantidade = float(str(data['quantidade']).replace(',', '.'))
        fator = float(str(data['fator']).replace(',', '.'))
        emissao = quantidade * fator
        return jsonify({'emissao': round(emissao, 3)})
    except Exception as e:
        return jsonify({'erro': str(e)}), 400

@app.route('/exportar', methods=['POST'])
def exportar():
    entries = request.get_json()
    output = io.StringIO()
    writer = csv.writer(output, delimiter=';')
    writer.writerow(['atividade', 'quantidade', 'fator_kgCO2e_por_unidade', 'emissao_kgCO2e'])
    for e in entries:
        writer.writerow([e['atividade'], e['quantidade'], e['fator'], e['emissao']])
    output.seek(0)

    return send_file(
        io.BytesIO(output.getvalue().encode('utf-8')),
        mimetype='text/csv',
        as_attachment=True,
        download_name='emissoes.csv'
    )

if __name__ == '__main__':
    app.run(debug=True)
