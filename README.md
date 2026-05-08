# FastAPI Frontend Project 🚀

A modern, full-stack web application built with **FastAPI** backend and vanilla **HTML/CSS/JavaScript** frontend. This project demonstrates seamless integration between a Python REST API and a responsive web interface.

## Features ✨

- **FastAPI Backend**: High-performance Python web framework for building REST APIs
- **Responsive Frontend**: Clean and modern UI built with vanilla HTML, CSS, and JavaScript
- **Static File Management**: Efficient serving of CSS and other static assets
- **Template Rendering**: Dynamic HTML rendering with proper file handling
- **Multiple API Endpoints**: RESTful endpoints demonstrating different functionalities

## Project Structure 📁

```
fastapi-frontend-project/
├── main.py                 # FastAPI application and endpoint definitions
├── templates/
│   └── index.html         # Main frontend HTML file
├── static/
│   └── style.css          # Stylesheet for the web interface
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore rules
└── myenv/                # Virtual environment (not included in repo)
```

## API Endpoints 🔌

| Endpoint | Method | Description | Response |
|----------|--------|-------------|----------|
| `/` | GET | Main frontend page | HTML page |
| `/message` | GET | Get a welcome message | `{"message": "Hello From FastAPI 🚀"}` |
| `/name` | GET | Get developer name | `{"name": "Shivam Kumar"}` |
| `/course` | GET | Get course info | `{"course": "FastAPI + Frontend Project"}` |
| `/status` | GET | Get server status | `{"status": "Server Running Successfully ✅"}` |

## Installation & Setup 🛠️

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/fastapi-frontend-project.git
cd fastapi-frontend-project
```

### Step 2: Create Virtual Environment
```bash
# On Windows
python -m venv myenv
myenv\Scripts\activate

# On macOS/Linux
python3 -m venv myenv
source myenv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
uvicorn main:app --reload
```

The application will start on `http://localhost:8000`

## Usage 🎯

1. **Open your browser** and navigate to `http://localhost:8000`
2. **Click any button** on the frontend to test different API endpoints
3. **View responses** displayed on the page in real-time

### Frontend Buttons:
- **Get Message**: Fetches welcome message from backend
- **Get Name**: Displays developer information
- **Get Course**: Shows course details
- **Get Status**: Checks server health status

## Technology Stack 💻

### Backend
- **FastAPI**: Modern, fast web framework for building APIs
- **Uvicorn**: ASGI server for running FastAPI
- **Python 3.x**: Programming language

### Frontend
- **HTML5**: Markup structure
- **CSS3**: Styling and responsive design
- **Vanilla JavaScript**: Interactive functionality (no frameworks)

## Key Features Explained 📚

### 1. Static Files Management
```python
app.mount("/static", StaticFiles(directory="static"), name="static")
```
Serves CSS and other static assets efficiently using FastAPI's built-in StaticFiles.

### 2. Dynamic HTML Rendering
```python
with open(os.path.join(BASE_DIR, "templates", "index.html"), "r") as f:
    return HTMLResponse(f.read())
```
Reads and returns HTML templates dynamically for optimized performance.

### 3. Asynchronous Endpoints
```python
@app.get("/message")
async def message():
    return {"message": "Hello From FastAPI 🚀"}
```
Uses async/await for high-performance, non-blocking API responses.

### 4. Frontend-Backend Communication
The frontend uses `fetch API` to make asynchronous requests to backend endpoints:
```javascript
let response = await fetch("/message")
let data = await response.json()
document.getElementById("output").innerHTML = data.message
```

## Development Workflow 🔄

1. **Modify backend** in `main.py` - changes auto-reload with `--reload` flag
2. **Update frontend** in `templates/index.html` - refresh browser to see changes
3. **Style updates** in `static/style.css` - applied instantly on refresh

## Troubleshooting 🔧

### Server won't start
- Ensure virtual environment is activated
- Check if port 8000 is already in use
- Verify all dependencies are installed: `pip install -r requirements.txt`

### Static files not loading
- Check that `static` folder exists with `style.css` inside
- Verify relative paths in HTML file: `href="/static/style.css"`

### API endpoints returning errors
- Check browser console for error messages (F12 → Console)
- Verify FastAPI server is running (check terminal output)
- Test endpoints using browser or Postman (e.g., `http://localhost:8000/message`)

## Contributing 🤝

Contributions are welcome! Feel free to:
- Submit bug reports in Issues
- Create Pull Requests with improvements
- Suggest new features

## License 📄

This project is open source and available under the MIT License.

## Author 👨‍💻

**Shivam Kumar**

---

## Quick Commands 📋

```bash
# Activate virtual environment
myenv\Scripts\activate          # Windows
source myenv/bin/activate       # macOS/Linux

# Run development server
uvicorn main:app --reload

# Test API endpoints
curl http://localhost:8000/message
curl http://localhost:8000/name
curl http://localhost:8000/course
curl http://localhost:8000/status

# Deactivate virtual environment
deactivate
```

---

**Happy Coding! 🎉**

For more information, visit [FastAPI Documentation](https://fastapi.tiangolo.com/)
