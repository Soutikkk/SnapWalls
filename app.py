import os
import logging
from urllib.parse import quote

import requests
from dotenv import load_dotenv
from flask import Flask, Response, render_template, request

load_dotenv()

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)

UNSPLASH_ACCESS_KEY = os.getenv("UNSPLASH_API_KEY")

UNSPLASH_SEARCH_URL = "https://api.unsplash.com/search/photos"

session = requests.Session()
session.headers.update({
    "Accept-Version": "v1",
    "User-Agent": "WallpaperDownloader/1.0"
})


def search_images(query: str, per_page: int = 15):
    """
    Search wallpapers from Unsplash.
    Returns (images, error)
    """

    if not UNSPLASH_ACCESS_KEY:
        return [], "Unsplash API key is missing."

    params = {
        "query": query,
        "per_page": per_page,
        "client_id": UNSPLASH_ACCESS_KEY
    }

    try:
        response = session.get(
            UNSPLASH_SEARCH_URL,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        images = []

        for item in data.get("results", []):

            images.append({
                "id": item["id"],
                "thumb": item["urls"]["small"],
                "regular": item["urls"]["regular"],
                "full": item["urls"]["full"],
                "download": item["links"]["download"],
                "alt": item.get("alt_description") or "Wallpaper"
            })

        if not images:
            return [], f"No wallpapers found for '{query}'."

        return images, None

    except requests.exceptions.HTTPError:

        code = response.status_code

        if code == 401:
            return [], "Invalid Unsplash API key."

        if code == 403:
            return [], "Unsplash rate limit exceeded."

        return [], f"Unsplash API returned status code {code}."

    except requests.exceptions.Timeout:
        return [], "Connection timed out."

    except requests.exceptions.RequestException as e:
        logging.exception(e)
        return [], "Unable to connect to Unsplash."


@app.route("/")
def index():

    query = request.args.get("query", "").strip()

    images = []
    error = None

    if query:
        images, error = search_images(query)

    return render_template(
        "index.html",
        images=images,
        query=query,
        error=error
    )


@app.route("/download")
def download():

    image_url = request.args.get("url", "").strip()
    image_id = request.args.get("id", "wallpaper")

    if not image_url:
        return "Missing image URL.", 400

    try:

        response = session.get(
            image_url,
            stream=True,
            timeout=20
        )

        response.raise_for_status()

        filename = quote(image_id) + ".jpg"

        return Response(
            response.iter_content(8192),
            content_type=response.headers.get(
                "Content-Type",
                "image/jpeg"
            ),
            headers={
                "Content-Disposition": f'attachment; filename="{filename}"',
                "Cache-Control": "no-cache"
            }
        )

    except requests.exceptions.RequestException:
        return "Unable to download image.", 500


if __name__ == "__main__":

    if not UNSPLASH_ACCESS_KEY:
        logging.warning("UNSPLASH_API_KEY not found.")

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
