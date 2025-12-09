from flask import Flask, render_template, request, redirect, url_for, send_from_directory, flash, jsonify
import os
from werkzeug.utils import secure_filename
import datetime
import openai

import mysql.connector

db_config = {
    'host': 'localhost',
    'user': 'asse',
    'password': '123456789',
    'database': 'visualizza_file_db'
}

def get_db_connection():
    return mysql.connector.connect(**db_config)

app = Flask(__name__)
app.secret_key = 'una-chiave-segreta-per-flash'

# Configurazione cartella upload
UPLOAD_FOLDER = os.path.join(os.getcwd(), 'data')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif', 'csv', 'json', 'zip'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_file_size(filepath):
    size = os.path.getsize(filepath)
    if size < 1024:
        return f"{size} bytes"
    elif size < 1024 * 1024:
        return f"{size/1024:.2f} KB"
    elif size < 1024 * 1024 * 1024:
        return f"{size/(1024*1024):.2f} MB"
    else:
        return f"{size/(1024*1024*1024):.2f} GB"

# Imposta la chiave API OpenAI da variabile d'ambiente
openai.api_key = os.getenv("OPENAI_API_KEY")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        flash('Nessun file selezionato.', 'error')
        return redirect(url_for('index'))

    file = request.files['file']
    if file.filename == '':
        flash('Nessun file selezionato.', 'error')
        return redirect(url_for('index'))

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        # ---------- NUOVO: inserimento nel DB ----------
        upload_date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file_size_bytes = os.path.getsize(filepath)  # in byte
        path = filepath

        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO files (filename, upload_date, file_size, path)
                VALUES (%s, %s, %s, %s)
                """,
                (filename, upload_date, file_size_bytes, path)
            )
            conn.commit()
            cursor.close()
            conn.close()
        except Exception as e:
            flash(f'Errore nel salvataggio nel database: {e}', 'error')
        # ------------------------------------------------

        flash(f'File "{filename}" caricato con successo!', 'success')
        return redirect(url_for('dashboard'))
    else:
        flash('Estensione del file non permessa.', 'error')
        return redirect(url_for('index'))

@app.route('/dashboard')
def dashboard():
    search_query = request.args.get('q', '').lower()

    files_data = []
    for filename in os.listdir(app.config['UPLOAD_FOLDER']):
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        upload_date = datetime.datetime.fromtimestamp(
            os.path.getmtime(filepath)
        ).strftime("%Y-%m-%d %H:%M:%S")
        file_size = get_file_size(filepath)
        files_data.append({
            'filename': filename,
            'upload_date': upload_date,
            'file_size': file_size
        })

    files_data.sort(key=lambda x: x['upload_date'], reverse=True)

    if search_query:
        files_data = [
            f for f in files_data
            if search_query in f['filename'].lower()
        ]

    return render_template('dashboard.html',
                           files_data=files_data,
                           search_query=search_query)

@app.route('/download/<filename>')
def download_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename, as_attachment=True)

@app.route('/delete/<filename>', methods=['POST'])
def delete_file(filename):
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    if os.path.exists(filepath):
        os.remove(filepath)
        flash(f'File "{filename}" eliminato con successo.', 'success')
    else:
        flash(f'File "{filename}" non trovato.', 'error')
    return redirect(url_for('dashboard'))

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message')

    if not user_message:
        return jsonify({'error': 'Nessun messaggio fornito'}), 400

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "Sei un assistente che aiuta a gestire i file di backup."},
                {"role": "user", "content": user_message}
            ],
            max_tokens=150,
            temperature=0.7
        )
        reply = response['choices'][0]['message']['content']
        return jsonify({'response': reply})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/chatbot')
def chatbot_page():
    return render_template('chat.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
