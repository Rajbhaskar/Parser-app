import os
import math
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import pandas as pd
from werkzeug.utils import secure_filename

# Initialize Flask app
app = Flask(__name__)

# Environment-based configuration
ENVIRONMENT = os.getenv('FLASK_ENV', 'development')
DEBUG = ENVIRONMENT == 'development'

# Enable CORS with environment-based configuration
if DEBUG:
    # Allow all origins in development
    CORS(app, resources={
        r"/*": {
            "origins": "*",
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"]
        }
    })
else:
    # Restrict CORS in production - replace with your actual domain
    ALLOWED_ORIGINS = os.getenv('ALLOWED_ORIGINS', 'https://your-app.vercel.app').split(',')
    CORS(app, resources={
        r"/*": {
            "origins": ALLOWED_ORIGINS,
            "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"]
        }
    })

# Configuration
UPLOAD_FOLDER = '/tmp/uploads'  # Use /tmp for Vercel serverless
ALLOWED_EXTENSIONS = {'xlsx', 'xls'}

# Ensure upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

def allowed_file(filename):
    """Check if the file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    """Serve the HTML page"""
    return send_from_directory('.', 'index.html')

@app.route('/upload', methods=['POST', 'OPTIONS'])
def upload_file():
    """Handle Excel file uploads using multipart/form-data"""
    print("=== UPLOAD REQUEST RECEIVED ===")
    print(f"Request method: {request.method}")
    print(f"Request files: {list(request.files.keys())}")
    print(f"Request form: {list(request.form.keys())}")
    
    # Handle CORS preflight request
    if request.method == 'OPTIONS':
        response = jsonify({'message': 'OK'})
        response.headers.add('Access-Control-Allow-Origin', '*')
        response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
        response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
        return response
    
    try:
        # 1. Accept the uploaded Excel file using request.files
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        # Check if file was selected
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Check if file type is allowed
        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Only .xlsx and .xls files are allowed'}), 400
        
        if file:
            # Secure the filename
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            
            # 2. Save the file temporarily in /tmp/uploads
            file.save(filepath)
            
            try:
                # 3. Use pandas.read_excel to read the file
                df = pd.read_excel(filepath)
                
                # Get original row count for reporting
                original_rows = len(df)
                
                # 4. Clean the DataFrame (generic approach):
                
                # Remove completely empty rows (all columns are NaN)
                df_cleaned = df.dropna(how='all')
                
                # Get basic statistics before detailed cleaning
                rows_after_empty_removal = len(df_cleaned)
                
                # Apply generic data type detection and conversion
                for column in df_cleaned.columns:
                    col_data = df_cleaned[column]
                    
                    # Skip if column is completely empty
                    if col_data.isna().all():
                        continue
                    
                    # Try to convert to numeric if it looks like numbers
                    if col_data.dtype == 'object':
                        # Check if it could be numeric
                        non_null_values = col_data.dropna()
                        if len(non_null_values) > 0:
                            # Try to convert to numeric
                            numeric_converted = pd.to_numeric(non_null_values, errors='coerce')
                            if not numeric_converted.isna().all():
                                # If most values can be converted to numeric, do the conversion
                                df_cleaned[column] = pd.to_numeric(df_cleaned[column], errors='coerce')
                                continue
                            
                            # Try to convert to datetime
                            try:
                                datetime_converted = pd.to_datetime(non_null_values, errors='coerce')
                                if not datetime_converted.isna().all():
                                    # If most values can be converted to datetime, do the conversion
                                    df_cleaned[column] = pd.to_datetime(df_cleaned[column], errors='coerce')
                                    # Convert to string format for JSON serialization
                                    df_cleaned[column] = df_cleaned[column].dt.strftime('%Y-%m-%d %H:%M:%S')
                                    # Replace 'NaT' string with None for clean JSON
                                    df_cleaned[column] = df_cleaned[column].replace('NaT', None)
                                    continue
                            except:
                                pass
                    
                    # For other data types, ensure they're JSON serializable
                    if df_cleaned[column].dtype == 'object':
                        # Convert any remaining object types to string, handling NaN
                        df_cleaned[column] = df_cleaned[column].astype(str)
                        df_cleaned[column] = df_cleaned[column].replace('nan', None)
                
                # Remove rows that are completely empty after data type conversion
                df_cleaned = df_cleaned.dropna(how='all')
                
                # 5. Convert the cleaned DataFrame to JSON using df.to_dict(orient="records")
                # Handle special pandas data types for JSON serialization
                df_for_json = df_cleaned.copy()
                for column in df_for_json.columns:
                    if df_for_json[column].dtype == 'Int64':
                        # Convert nullable integers to regular integers for JSON
                        df_for_json[column] = df_for_json[column].astype('object')
                
                # Convert to dict first
                cleaned_data = df_for_json.to_dict(orient="records")
                
                # Replace NaN and inf values with None for valid JSON
                for row in cleaned_data:
                    for key, value in row.items():
                        if pd.isna(value) or (isinstance(value, float) and (math.isnan(value) or math.isinf(value))):
                            row[key] = None
                
                # Get final row count
                final_rows = len(df_cleaned)
                
                # Analyze column types for reporting
                column_info = {}
                for column in df_cleaned.columns:
                    dtype = str(df_cleaned[column].dtype)
                    non_null_count = df_cleaned[column].count()
                    column_info[column] = {
                        'data_type': dtype,
                        'non_null_values': int(non_null_count),
                        'null_values': int(len(df_cleaned) - non_null_count)
                    }
                
                # Get basic info about the cleaned file
                file_info = {
                    'filename': filename,
                    'original_rows': original_rows,
                    'rows_after_empty_removal': rows_after_empty_removal,
                    'final_rows': final_rows,
                    'rows_removed': original_rows - final_rows,
                    'columns': len(df_cleaned.columns),
                    'column_names': df_cleaned.columns.tolist(),
                    'column_info': column_info
                }
                
                # Clean up - remove the temporary file
                os.remove(filepath)
                
                # 6. Return the JSON as a response
                return jsonify({
                    'message': 'File uploaded and processed successfully',
                    'file_info': file_info,
                    'data': cleaned_data
                }), 200
                
            except Exception as e:
                # Clean up file if processing failed
                if os.path.exists(filepath):
                    os.remove(filepath)
                return jsonify({'error': f'Error processing Excel file: {str(e)}'}), 500
    
    except Exception as e:
        return jsonify({'error': f'Upload failed: {str(e)}'}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'message': 'Flask Excel Upload API is running'}), 200

# For local development only
if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(debug=DEBUG, host='0.0.0.0', port=port) 