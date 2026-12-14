# Installation Guide
This guide walks through setting up thesisko-ocr on:
- Linux (Debian/Ubuntu), including Ubuntu on WSL
- Windows using PowerShell

## Prereqs
- Python 3.14
- git

Check your versions:  
### Linux/WSL
```
    python3 --version
    git --version
```
### Windows (PowerShell)
```
    python --version
    git --version
```

## 1. Get the code
Fork the repository first, then clone your fork (see the **Step 1** in [CONTRIBUTING](./CONTRIBUTING.md))

## 2. Install Tesseract OCR
### Linux/WSL
```
    sudo apt install tesseract-ocr
    tesseract --version
```
### Windows (PowerShell)
1. Install it with winget
```
    winget install UB-Mannheim.TesseractOCR
```
2. Add `C:\Program Files\Tesseract-OCR` to your `PATH`:
- Press `Window`, search **Edit the system environment variables**, and open it
- Click **Environment Variables**
- Select `Path` (under User or System variables) and click `Edit`
- Click `New`, paste `C:\Program Files\Tesseract-OCR`, then OK on every window

3. Close the reopen PowerShell, then verify:
```
    tesseract --version
```
## 3. Create a Virtual Environment
For this step, make sure you are already inside the cloned repository folder on your local machine.
### Linux/WSL
```bash
    python3 -m venv .venv
    source .venv/bin/activate
```
### Windows (PowerShell)
```powershell
    python -m venv .venv
    .venv\Scripts\Activate.ps1
```
If PowerShell blocks the script with an erro about execution policies, run this once, then activate again:
```powershell
    Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```
### Windows (PowerShell)
```bat
    python -m venv .venv
    .venv\Scripts\activate.bat
```
Your prompt should now start with `(.venv)`

## 4. Install Python Dependencies
With the virtual environment active, install everything with one command (same for Linux and Windows)
```bash
pip install -r requirements.txt
```

### Adding a new package
If you add a library to the project, install it, then add its name to `requirements.txt` and commit the change in the same pull request

## 5. Verify the installation
```bash
    python -c "import fitz, cv2, pytesseract, numpy, streamlit; print('All packages imported successfully')"
    python -c "import pytesseract; print('Tesseract version:', pytesseract.get_tesseract_version())"
```