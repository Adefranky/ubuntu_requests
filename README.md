# Ubuntu Image Fetcher 

> *"I am because we are"* — Ubuntu Philosophy  

This project is inspired by the wisdom of **Ubuntu**, which emphasizes community, respect, and sharing.  
The **Ubuntu Image Fetcher** is a simple Python tool that allows you to mindfully collect images from the web, organize them, and share them with others.

---

##  Features
-  Fetch one or multiple images from the web using their URLs  
-  Save all images in a directory called **`Fetched_Images`**  
-  Extract filenames automatically or generate unique ones  
- 🛡 Respectful precautions:
  - Gracefully handles network errors  
  - Checks content type to ensure only images are downloaded  
  - Prevents overwriting duplicates (auto-renames files)  
-  Inspired by Ubuntu principles:
  - **Community** → Connects to the wider web  
  - **Respect** → Handles errors gracefully  
  - **Sharing** → Organizes fetched images for later use  
  - **Practicality** → Serves a real need  

---

##  Requirements
- Python 3.x  
- [Requests](https://pypi.org/project/requests/) library  

Install dependencies:
```bash
pip install requests
