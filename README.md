# 🎥 Facebook Video Downloader Pro

A fast, secure, and user-friendly web application to download Facebook videos and photos in HD quality. Built with FastAPI and modern web technologies.

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)


## ✨ Features

- 🚀 **Ultra Fast Downloads** - Download videos in seconds
- 🔒 **Secure & Private** - No data storage, complete privacy
- ♾️ **Unlimited Downloads** - No daily limits or restrictions
- 📱 **Responsive Design** - Works perfectly on all devices
- 🎨 **Modern UI** - Beautiful and intuitive interface
- 📷 **Photo Support** - Download both videos and photos
- 🎯 **HD Quality** - Get the best quality available

## 🖼️ Screenshot

The application features a modern, animated interface with:
- Gradient backgrounds and smooth animations
- Real-time download progress
- Flash message notifications
- Developer profile card
- Responsive mobile design

## 🛠️ Technologies Used

- **Backend**: FastAPI (Python web framework)
- **Frontend**: HTML5, CSS3, JavaScript
- **HTTP Client**: Requests library
- **Server**: Uvicorn ASGI server
- **Templating**: Jinja2

## 📋 Prerequisites

- Python 3.11 or higher
- pip (Python package manager)

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/HafizRehan5833/project_facebook_video_downloader.git
   cd Fb_Downloder-main
   ```

2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 🎮 Usage

1. **Start the server**
   ```bash
   python app.py
   ```
   
   Or using uvicorn directly:
   ```bash
   uvicorn app:app --host 0.0.0.0 --port 5000
   ```

2. **Open your browser**
   Navigate to `http://localhost:5000`

3. **Download videos**
   - Paste a Facebook video URL (facebook.com or fb.watch)
   - Click "Download Now"
   - Wait for processing
   - Click the download button to save your video/photo

## 📁 Project Structure

```
Fb_Downloder-main/
├── app.py                 # Main FastAPI application
├── requirements.txt       # Python dependencies
├── pyproject.toml        # Project metadata and dependencies
├── README.md             # Project documentation
├── .gitignore            # Git ignore rules
├── .python-version       # Python version specification
├── static/
│   └── downloads/        # Downloaded files directory
├── templates/
│   └── index.html        # Main HTML template with CSS/JS
└── __pycache__/          # Python bytecode cache
```

## 🔧 Configuration

The application uses the following default settings:

- **Host**: `0.0.0.0` (accessible from network)
- **Port**: `5000`
- **Download Folder**: `static/downloads/`
- **Allowed Extensions**: `.mp4`, `.jpg`

To modify these settings, edit the `app.py` file:

```python
DOWNLOAD_FOLDER = 'static/downloads'
ALLOWED_EXTENSIONS = {'mp4'}
```

## 🌐 API Endpoints

### GET `/`
Returns the main HTML page with the download form.

### POST `/`
Handles video download requests.

**Form Data:**
- `video_url` (string, required): Facebook video/photo URL

**Response:**
- Success: Returns HTML page with download link
- Error: Returns HTML page with error message

## 🔐 Security Features

- Session middleware for secure flash messages
- URL validation (only Facebook URLs accepted)
- Input sanitization
- No persistent data storage
- Secure cookie generation

## 🎨 UI Features

- Modern gradient design
- Smooth animations using Animate.css
- Font Awesome icons
- Responsive grid layout
- Interactive developer profile card
- Real-time form validation
- Loading states and spinners

## 🐛 Troubleshooting

**Video won't download:**
- Ensure the URL is a valid Facebook video link
- Check if the video is public (private videos can't be downloaded)
- Verify your internet connection

**Server won't start:**
- Check if port 5000 is already in use
- Ensure all dependencies are installed
- Verify Python version (3.11+)

**Import errors:**
- Run `pip install -r requirements.txt` again
- Check Python environment is activated

## 📝 Dependencies

```
fastapi>=0.120.0
python-multipart>=0.0.20
requests>=2.32.5
uvicorn>=0.38.0
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 👨‍💻 Developer

**Mahdi Hasan**
- Role: Python Automation Developer
- GitHub: [@HafizRehan5833](https://github.com/HafizRehan5833)
- Linkedin: (https://www.linkedin.com/in/hafiz-muhammad-rehan-892a87384/)
- WhatsApp: [+923019201234](https://wa.me/+923019201234)

## ⚖️ Legal Disclaimer

This tool is for educational purposes only. Users are responsible for complying with Facebook's Terms of Service and copyright laws. Only download videos you have permission to download.

## 🙏 Acknowledgments

- FastAPI for the amazing web framework
- Font Awesome for the icons
- Animate.css for the animations
- The open-source community


Made with ❤️ by Hafiz Muhammad Rehan
