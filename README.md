# Flask Excel Upload Backend

A Python Flask backend that accepts Excel file uploads via multipart/form-data and processes them using pandas.

## Features

- Excel file upload endpoint (`/upload`)
- CORS enabled for all origins
- File validation (only .xlsx and .xls files)
- Automatic Excel processing with pandas
- JSON response with file data and metadata
- Temporary file cleanup after processing

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Start the Flask server:
```bash
python app.py
```

2. The server will start on `http://localhost:5000`

## API Endpoints

### POST /upload
Upload an Excel file for processing.

**Request:**
- Method: POST
- Content-Type: multipart/form-data
- Body: Form data with 'file' field containing the Excel file

**Response:**
```json
{
  "message": "File uploaded and processed successfully",
  "file_info": {
    "filename": "example.xlsx",
    "rows": 10,
    "columns": 3,
    "column_names": ["Column1", "Column2", "Column3"]
  },
  "data": [
    {"Column1": "value1", "Column2": "value2", "Column3": "value3"},
    ...
  ]
}
```

### GET /
Health check endpoint.

**Response:**
```json
{
  "message": "Flask Excel Upload API is running"
}
```

## File Structure

```
parser/
├── app.py              # Main Flask application
├── requirements.txt    # Python dependencies
├── uploads/           # Temporary upload folder
└── README.md          # This file
```

## Usage Example

You can test the upload endpoint using curl:

```bash
curl -X POST -F "file=@your_excel_file.xlsx" http://localhost:5000/upload
```

Or use tools like Postman to send multipart/form-data requests to the `/upload` endpoint. 