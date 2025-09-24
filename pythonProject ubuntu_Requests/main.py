import os
import requests
from urllib.parse import urlparse
from datetime import datetime

def fetch_image():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web 🌍\n")

    # 1. Prompt the user for a URL
    url = input("https://example.com/ubuntu-wallpaper.jpg").strip()

    try:
        # 2. Make the directory if it doesn’t exist
        save_dir = "Fetched_Images"
        os.makedirs(save_dir, exist_ok=True)

        # 3. Send HTTP request
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Raise error for bad status codes

        # 4. Extract filename from URL or generate one
        path = urlparse(url).path
        filename = os.path.basename(path)

        if not filename:  # If no filename in URL
            filename = "downloaded_image.jpg"

        filepath = os.path.join(save_dir, filename)

        # 5. Save the image in binary mode
        with open(filepath, "wb") as f:
            for chunk in response.iter_content(1024):
                f.write(chunk)

        print(f"\n✅ Successfully fetched: {filename}")
        print(f"📂 Image saved to {filepath}")

    except requests.exceptions.MissingSchema:
        print("❌ Error: Invalid URL. Please include http:// or https://")
    except requests.exceptions.ConnectionError:
        print("❌ Error: Failed to connect. Check your internet or URL.")
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e}")
    except Exception as e:
        print(f"❌ Unexpected Error: {e}")

    print("\nConnection strengthened. Community enriched. ✨")

if _name_ == "_main_":
    fetch_image()
