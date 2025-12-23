from flask import Flask, request, render_template
from markupsafe import escape

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/data', methods=['POST'])
def index():
    if request.method == 'POST':
        nama = request.form.get('input_nama')
        nim = request.form.get('input_nim')
        
        nama = escape(nama)
        nim = escape(nim)

    return render_template('index.html', kirim_nama=nama, kirim_nim=nim)
    
