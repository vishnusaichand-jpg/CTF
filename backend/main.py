from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import magic
import os
import subprocess

app = FastAPI(title="VULCAN-CTF Engine")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"status": "VULCAN-X Engine Running", "version": "1.0.0"}

# --- CRYPTO MODULE ---
@app.post("/api/crypto/decode")
async def decode_cipher(text: str = Form(...)):
    # Placeholder for Ciphey integration
    # For now, let's just do a basic check
    return {
        "original": text,
        "results": [
            {"method": "Base64", "output": "Sample Decoded Text"},
            {"method": "ROT13", "output": "Sample Decoded Text"}
        ]
    }

# --- FORENSICS MODULE ---
@app.post("/api/forensics/analyze")
async def analyze_file(file: UploadFile = File(...)):
    contents = await file.read()
    file_type = magic.from_buffer(contents)
    
    # Run basic strings analysis
    temp_path = f"temp_{file.filename}"
    with open(temp_path, "wb") as f:
        f.write(contents)
    
    # basic strings extraction (first 10)
    try:
        strings_out = subprocess.check_output(["strings", temp_path]).decode().splitlines()[:20]
    except:
        strings_out = ["Error running strings"]
    
    os.remove(temp_path)
    
    return {
        "filename": file.filename,
        "type": file_type,
        "size": len(contents),
        "strings_preview": strings_out
    }

# --- WEB MODULE ---
@app.post("/api/web/scan")
async def scan_url(url: str = Form(...)):
    # Simple request to see headers
    import requests
    try:
        r = requests.get(url, timeout=5)
        return {
            "url": url,
            "status": r.status_code,
            "headers": dict(r.headers),
            "hints": ["Check robots.txt", "Look for hidden directories"]
        }
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
