import os
import sqlite3
import uuid
from datetime import datetime
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from werkzeug.utils import secure_filename
import magic
import PyPDF2

app = Flask(__name__)
CORS(app)

# Configurações
UPLOAD_FOLDER = '/data/uploads'
DATABASE_PATH = '/data/database/documents.db'
ALLOWED_EXTENSIONS = {'pdf'}

# Criar diretórios se não existirem
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(os.path.dirname(DATABASE_PATH), exist_ok=True)

def allowed_file(filename):
    """Verifica se o arquivo tem extensão permitida"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def init_database():
    """Inicializa o banco de dados SQLite"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS documents (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            filename TEXT NOT NULL,
            original_filename TEXT NOT NULL,
            file_size INTEGER,
            upload_date TEXT,
            author TEXT,
            description TEXT,
            tags TEXT,
            page_count INTEGER
        )
    ''')
    
    conn.commit()
    conn.close()

def extract_pdf_info(file_path):
    """Extrai informações básicas do PDF"""
    try:
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            page_count = len(pdf_reader.pages)
            
            # Tentar extrair metadados
            metadata = pdf_reader.metadata
            author = metadata.get('/Author', '') if metadata else ''
            
            return {
                'page_count': page_count,
                'author': author
            }
    except Exception as e:
        print(f"Erro ao extrair informações do PDF: {e}")
        return {'page_count': 0, 'author': ''}

@app.route('/api/health', methods=['GET'])
def health_check():
    """Endpoint de verificação de saúde"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

@app.route('/api/documents', methods=['GET'])
def get_documents():
    """Lista todos os documentos"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, title, original_filename, file_size, upload_date, 
                   author, description, tags, page_count
            FROM documents 
            ORDER BY upload_date DESC
        ''')
        
        documents = []
        for row in cursor.fetchall():
            documents.append({
                'id': row[0],
                'title': row[1],
                'original_filename': row[2],
                'file_size': row[3],
                'upload_date': row[4],
                'author': row[5],
                'description': row[6],
                'tags': row[7].split(',') if row[7] else [],
                'page_count': row[8]
            })
        
        conn.close()
        return jsonify({'documents': documents})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/documents/<document_id>', methods=['GET'])
def get_document(document_id):
    """Obtém detalhes de um documento específico"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, title, filename, original_filename, file_size, upload_date,
                   author, description, tags, page_count
            FROM documents 
            WHERE id = ?
        ''', (document_id,))
        
        row = cursor.fetchone()
        if not row:
            return jsonify({'error': 'Documento não encontrado'}), 404
        
        document = {
            'id': row[0],
            'title': row[1],
            'filename': row[2],
            'original_filename': row[3],
            'file_size': row[4],
            'upload_date': row[5],
            'author': row[6],
            'description': row[7],
            'tags': row[8].split(',') if row[8] else [],
            'page_count': row[9]
        }
        
        conn.close()
        return jsonify(document)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/documents', methods=['POST'])
def upload_document():
    """Faz upload de um novo documento"""
    try:
        # Verificar se o arquivo foi enviado
        if 'file' not in request.files:
            return jsonify({'error': 'Nenhum arquivo foi enviado'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'Nenhum arquivo selecionado'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Apenas arquivos PDF são permitidos'}), 400
        
        # Gerar ID único e nome seguro do arquivo
        document_id = str(uuid.uuid4())
        original_filename = file.filename
        secure_name = secure_filename(original_filename)
        filename = f"{document_id}_{secure_name}"
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        
        # Salvar arquivo
        file.save(file_path)
        
        # Obter informações do arquivo
        file_size = os.path.getsize(file_path)
        pdf_info = extract_pdf_info(file_path)
        
        # Obter metadados do formulário
        title = request.form.get('title', original_filename)
        author = request.form.get('author', pdf_info.get('author', ''))
        description = request.form.get('description', '')
        tags = request.form.get('tags', '')
        
        # Salvar no banco de dados
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO documents 
            (id, title, filename, original_filename, file_size, upload_date, 
             author, description, tags, page_count)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            document_id, title, filename, original_filename, file_size,
            datetime.now().isoformat(), author, description, tags,
            pdf_info.get('page_count', 0)
        ))
        
        conn.commit()
        conn.close()
        
        return jsonify({
            'message': 'Documento enviado com sucesso',
            'document_id': document_id,
            'title': title
        }), 201
        
    except Exception as e:
        # Remover arquivo se houve erro
        if 'file_path' in locals() and os.path.exists(file_path):
            os.remove(file_path)
        return jsonify({'error': str(e)}), 500

@app.route('/api/files/<filename>', methods=['GET'])
def serve_file(filename):
    """Serve arquivos PDF para visualização/download"""
    try:
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        if not os.path.exists(file_path):
            return jsonify({'error': 'Arquivo não encontrado'}), 404
        
        return send_file(file_path, as_attachment=False, mimetype='application/pdf')
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/documents/<document_id>', methods=['DELETE'])
def delete_document(document_id):
    """Remove um documento"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        
        # Buscar informações do arquivo
        cursor.execute('SELECT filename FROM documents WHERE id = ?', (document_id,))
        row = cursor.fetchone()
        
        if not row:
            return jsonify({'error': 'Documento não encontrado'}), 404
        
        filename = row[0]
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        
        # Remover do banco de dados
        cursor.execute('DELETE FROM documents WHERE id = ?', (document_id,))
        conn.commit()
        conn.close()
        
        # Remover arquivo físico
        if os.path.exists(file_path):
            os.remove(file_path)
        
        return jsonify({'message': 'Documento removido com sucesso'})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/search', methods=['GET'])
def search_documents():
    """Busca documentos por título, autor ou tags"""
    try:
        query = request.args.get('q', '').strip()
        if not query:
            return jsonify({'documents': []})
        
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        
        search_term = f"%{query}%"
        cursor.execute('''
            SELECT id, title, original_filename, file_size, upload_date,
                   author, description, tags, page_count
            FROM documents 
            WHERE title LIKE ? OR author LIKE ? OR tags LIKE ? OR description LIKE ?
            ORDER BY upload_date DESC
        ''', (search_term, search_term, search_term, search_term))
        
        documents = []
        for row in cursor.fetchall():
            documents.append({
                'id': row[0],
                'title': row[1],
                'original_filename': row[2],
                'file_size': row[3],
                'upload_date': row[4],
                'author': row[5],
                'description': row[6],
                'tags': row[7].split(',') if row[7] else [],
                'page_count': row[8]
            })
        
        conn.close()
        return jsonify({'documents': documents})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    init_database()
    app.run(host='0.0.0.0', port=5000, debug=False)
