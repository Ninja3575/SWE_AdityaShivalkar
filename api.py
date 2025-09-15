from flask import Flask, jsonify, request, abort, render_template, send_from_directory, redirect
import os
import glob
import pyarrow.parquet as pq
from config import DATA_PATH as CFG_DATA_PATH, API_KEY

app = Flask(__name__)

# Use config-driven data directory
DATA_PATH = CFG_DATA_PATH

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/favicon.ico')
def favicon():
    static_dir = os.path.join(os.path.dirname(__file__), 'static')
    icon_svg = os.path.join(static_dir, 'favicon.svg')
    if os.path.exists(icon_svg):
        return send_from_directory(static_dir, 'favicon.svg')
    return redirect('/health')

@app.route('/latest-data')
def latest_data():
    # Optional API key guard if SAT_API_KEY is set
    if API_KEY:
        if request.headers.get('x-api-key') != API_KEY:
            abort(401)
    # Find latest parquet file
    parquet_files = glob.glob(os.path.join(DATA_PATH, "*.parquet"))
    if not parquet_files:
        return jsonify({"error": "No data available"}), 404
    
    latest_file = max(parquet_files, key=os.path.getctime)
    table = pq.read_table(latest_file)

    # Convert table to list of row dicts without pandas
    cols_dict = table.to_pydict()
    num_rows = table.num_rows
    start_idx = max(0, num_rows - 10)
    result = []
    for row_idx in range(start_idx, num_rows):
        row = {col_name: cols_dict[col_name][row_idx] for col_name in cols_dict}
        result.append(row)
    return jsonify(result)


@app.route('/health')
def health():
    exists = os.path.isdir(DATA_PATH)
    return jsonify({"status": "ok", "data_path": DATA_PATH, "exists": exists})

if __name__ == '__main__':
    app.run(port=5000)
