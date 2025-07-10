import os
from flask import Flask, render_template, send_from_directory

app = Flask(__name__, static_folder='assets', template_folder='.')
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key")

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/chippers')
def chippers():
    return send_from_directory('.', 'chippers.html')

@app.route('/catering')
def catering():
    return send_from_directory('.', 'catering.html')

@app.route('/bistro-on-green')
def bistro():
    return send_from_directory('.', 'bistro-on-green.html')

@app.route('/assets/<path:filename>')
def assets(filename):
    return send_from_directory('assets', filename)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
