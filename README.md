# SnapWalls - Wallpaper Downloader 📷✨

SnapWalls is a simple, beautiful, and fully responsive Python Flask web application that allows users to search, browse, and securely download high-quality images using the Unsplash API.

## Features

- **Search Wallpapers**: Instantly search for any keyword (e.g. "Space", "Minimalist", "City").
- **Direct Downloads**: Bypass right-click saving. Easily download high-resolution source images directly to your machine.
- **Beautiful UI**: Modern glassmorphic and elegant dark mode aesthetic built completely with raw CSS.
- **Responsive Layout**: Designed to look stunning on both desktop and mobile devices.
- **Robust Error Handling**: Checks for API rate limits and informs users immediately of errors.
- **Loading Animations**: Clean UI indicating when data is being fetched.

## Tech Stack

- **Backend**: Python 3, Flask framework, Requests library.
- **Frontend**: HTML5, Vanilla CSS3.
- **API**: [Unsplash Developer API](https://unsplash.com/developers)

## Getting Started

Follow the instructions below to run this project seamlessly on your local environment.

### 1. Prerequisites 

You will need Python 3.x installed on your operating system.

### 2. Clone the Repository

```bash
git clone https://github.com/Soutikkk/SnapWalls.git
cd SnapWalls
```

### 3. Setup Virtual Environment (Recommended)

```bash
python -m venv venv

# For Windows
.\venv\Scripts\activate

# For Mac/Linux
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Obtain Unsplash API Key

Since SnapWalls relies on the Unsplash API to fetch public image info, you must configure a key:
1. Head over to the [Unsplash Developer platform](https://unsplash.com/developers) and create a free account.
2. Select **New Application**, accept the terms, and give it a name.
3. Once created, scroll down on your application's dashboard to find your **Access Key**.
4. Open `app.py` in your code editor and inject the key into line 10 replacing `'YOUR_UNSPLASH_API_KEY'` OR set it as an environment variable named `UNSPLASH_API_KEY`.

### 6. Run the App

```bash
python app.py
```

The app will be accessible at: `http://127.0.0.1:5000/`. Enter a query and enjoy!

## License
MIT License. Feel free to use and modify the code as you please!
