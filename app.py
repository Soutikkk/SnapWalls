import os
import requests
from flask import Flask, render_template, request, Response

app = Flask(__name__)

# To use Unsplash API, you need an API key. 
# Get one by signing up at https://unsplash.com/developers
# For demonstration purposes, replace the default value with your API Key
UNSPLASH_ACCESS_KEY = os.environ.get("UNSPLASH_API_KEY", "YOUR_UNSPLASH_API_KEY")

@app.route("/", methods=["GET"])
def index():
    query = request.args.get("query")
    images = []
    error = None

    if query:
        # Check if user forgot to set their API key
        if UNSPLASH_ACCESS_KEY == "YOUR_UNSPLASH_API_KEY":
            error = "Please configure your Unsplash API Key in app.py to fetch images."
            return render_template("index.html", images=images, query=query, error=error)

        # Unsplash API endpoint
        url = f"https://api.unsplash.com/search/photos?query={query}&client_id={UNSPLASH_ACCESS_KEY}&per_page=15"
        
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                results = data.get("results", [])
                
                if not results:
                    error = f"No results found for '{query}'."
                else:
                    for item in results:
                        images.append({
                            "id": item["id"],
                            "url": item["urls"]["regular"],         # Display size
                            "download_url": item["urls"]["full"],   # Full resolution for download
                            "alt": item.get("alt_description") or "Wallpaper image"
                        })
            elif response.status_code == 401:
                error = "API Error: Unauthorized. Please check your Unsplash API Key."
            elif response.status_code == 403:
                error = "API Error: Rate Limit Exceeded. You have made too many requests."
            else:
                error = f"API Error: Failed to fetch images (Status Code {response.status_code})."
        except requests.exceptions.RequestException as e:
            error = f"Error connecting to the Unsplash API: {e}"

    return render_template("index.html", images=images, query=query, error=error)

@app.route("/download")
def download():
    """
    Downloads the image locally directly from the image URL via Flask so we can force a download header.
    """
    image_url = request.args.get("url")
    image_id = request.args.get("id", "wallpaper")
    
    if not image_url:
        return "Image URL is missing", 400

    try:
        # Stream the image to easily handle large files and memory footprint
        img_response = requests.get(image_url, stream=True, timeout=10)
        
        if img_response.status_code == 200:
            content_type = img_response.headers.get('Content-Type', 'image/jpeg')
            
            return Response(
                img_response.iter_content(chunk_size=10*1024),
                content_type=content_type,
                headers={"Content-Disposition": f"attachment; filename={image_id}.jpg"}
            )
        else:
            return f"Failed to download image from source (Status: {img_response.status_code})", 500
    except Exception as e:
        return f"Download Error: {str(e)}", 500


if __name__ == "__main__":
    print("WARNING: Make sure to replace YOUR_UNSPLASH_API_KEY with your actual Unsplash Access Key.")
    app.run(debug=True, port=5000)
