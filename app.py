from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware
import re
import requests
import random, string
import os

app = FastAPI()

# Add session middleware for flash messages
app.secret_key = "a3k7$#1r9!2jdlNcmwQ^z"
app.add_middleware(SessionMiddleware, secret_key=app.secret_key)

# Configuration
DOWNLOAD_FOLDER = 'static/downloads'
ALLOWED_EXTENSIONS = {'mp4'}

# Ensure download directory exists
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Setup templates
templates = Jinja2Templates(directory="templates")

print("Welcome to my app")
Fyle_type = None

def rand_str(n): 
    return ''.join(random.choices(string.ascii_letters + string.digits + '-_', k=n))

def download_video(video_url):
    try:
        global Fyle_type
        cookies = {
            'sb': rand_str(24),
            'fr': f"{rand_str(20)}.{rand_str(30)}.{rand_str(22)}..AAA.0.0.{(p:=rand_str(6))}.{rand_str(40)}",
            'datr': rand_str(24),
            'wd': f"1920x{random.choice([945, 1080, 1000])}",
            'ps_l': '1',
            'ps_n': '1'
        }
        headers = {
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'accept-language': 'en-US,en;q=0.9',
            'priority': 'u=0, i',
            'sec-ch-ua': '"Google Chrome";v="137", "Chromium";v="137", "Not/A)Brand";v="24"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'sec-fetch-dest': 'document',
            'sec-fetch-mode': 'navigate',
            'sec-fetch-site': 'none',
            'sec-fetch-user': '?1',
            'upgrade-insecure-requests': '1',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36',
        }
        # Send a GET request to the video URL
        print('\033[1;33m==================================================================================')
        print("\033[1;36mDownloading video from: \033[1;31m", video_url)
        response = requests.get(video_url, headers=headers, cookies=cookies).text.replace('\\', '')
        
        try:
            browser_native_hd_url = 'https://video' + re.findall(r'd_url":"https://video(.*?)"', response)[-1]
            output_file = "facebook_video.mp4"
            Fyle_type = "Video"
        except:
            browser_native_hd_url = re.search(r'"image":{"uri":"(.*?)"', response).group(1)
            output_file = "facebook_photo.jpg"
            Fyle_type = "Image"
        
        # Download the video
        response = requests.get(browser_native_hd_url, stream=True)
        filepath = os.path.join(DOWNLOAD_FOLDER, output_file)
        if response.status_code == 200:
            with open(filepath, "wb") as f:
                for chunk in response.iter_content(chunk_size=1024 * 1024):  # 1MB chunks
                    if chunk:
                        f.write(chunk)
            print("✅ \033[1;32mDownload complete:", output_file)
            return filepath
        else:
            print("❌ Failed to download, status code:", response.status_code)
            
    except Exception as e:
        print(f"An error occurred: {e}")
        return None

@app.get("/", response_class=HTMLResponse)
async def index_get(request: Request):
    """Display the homepage"""
    messages = request.session.get('messages', [])
    request.session['messages'] = []  # Clear messages after retrieving
    
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "download_link": None,
            "messages": messages
        }
    )

@app.post("/", response_class=HTMLResponse)
async def index_post(request: Request, video_url: str = Form("")):
    """Handle video download"""
    global Fyle_type
    
    video_url = video_url.strip()
    
    # Validation
    if not video_url:
        request.session.setdefault('messages', []).append(("error", "Please enter a valid Facebook video URL."))
        return RedirectResponse(url="/", status_code=303)
    
    # Validate Facebook URL
    if not any(domain in video_url for domain in ['facebook.com', 'fb.watch']):
        request.session.setdefault('messages', []).append(("error", "Please enter a valid Facebook video URL."))
        return RedirectResponse(url="/", status_code=303)
    
    # Try to download the video
    filename = download_video(video_url)
    
    if not filename:
        request.session.setdefault('messages', []).append(("error", "Could not download video. Please check the URL and try again."))
        return RedirectResponse(url="/", status_code=303)
    
    # Success - return page with download link
    messages = [("success", f"{Fyle_type} downloaded successfully!")]
    
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "download_link": filename,
            "messages": messages
        }
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=5000)
