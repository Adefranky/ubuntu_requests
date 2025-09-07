import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """Extract filename from URL or generate a unique one."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:  # If URL has no file part
        filename = "downloaded_image.jpg"
    return filename

def generate_unique_filename(filename):
    """Generate a unique filename if a duplicate exists."""
    base, ext = os.path.splitext(filename)
    counter = 1
    new_filename = filename
    while os.path.exists(os.path.join("Fetched_Images", new_filename)):
        new_filename = f"{base}_{counter}{ext}"
        counter += 1
    return new_filename

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Accept multiple URLs separated by spaces
    urls = input("Please enter one or more image URLs (separate with spaces): ").split()

    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)

    for url in urls:
        try:
            # Fetch the image
            response = requests.get(url, timeout=10)
            response.raise_for_status()  # Raise exception for bad status codes

            # Check content type header (important precaution)
            content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                print(f" Skipped: {url} (not an image, content type: {content_type})")
                continue

            # Extract filename
            filename = get_filename_from_url(url)

            # Prevent duplicates
            filename = generate_unique_filename(filename)

            # Save the image
            filepath = os.path.join("Fetched_Images", filename)
            with open(filepath, "wb") as f:
                f.write(response.content)

            print(f"Successfully fetched: {filename}")
            print(f"  Image saved to {filepath}\n")

        except requests.exceptions.RequestException as e:
            print(f" Connection error for {url}: {e}")
        except Exception as e:
            print(f" An error occurred for {url}: {e}")

    print("Connection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
