# Billboard 100 Spotify Playlist Creator

Create a Spotify playlist of the Billboard Hot 100 songs for any date in history—all with a single Python script!

This project uses web scraping to get the Billboard Hot 100 chart for a user-selected date, searches each song on Spotify, and automatically builds a private playlist in your Spotify account.

## Features

- Input any date (YYYY-MM-DD) to fetch Billboard Hot 100 songs from that week
- Scrapes song titles from billboard.com with BeautifulSoup
- Finds each track on Spotify and creates a private playlist in your account
- Uses environment variables to securely store API credentials

## Setup

1. **Clone the repository**
2. **Create a Spotify Developer App** at [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)  
   - Note your `CLIENT_ID`, `CLIENT_SECRET`
   - Set a Redirect URI (e.g., `http://localhost:8888/callback`)
3. **Create a `.env` file** in the project directory (see below):

    ```
    CLIENT_ID=your_client_id
    CLIENT_SECRET=your_client_secret
    OAUTH_TOKEN_URL=https://accounts.spotify.com/api/token
    OAUTH_AUTHORIZE_URL=https://accounts.spotify.com/authorize
    Redirect_URI=http://localhost:8888/callback
    ```

4. **Install requirements:**
    ```bash
    pip install -r requirements.txt
    ```

5. **Run the script:**
    ```bash
    python main.py
    ```
6. **Authorize the app in your browser** when prompted (first run).

## Requirements

- Python 3.8+
- [requests](https://pypi.org/project/requests/)
- [beautifulsoup4](https://pypi.org/project/beautifulsoup4/)
- [spotipy](https://spotipy.readthedocs.io/en/2.19.0/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)

## Example Usage

Which year do you want to travel to? Type the date in this format YYYY-MM-DD: 2010-09-25
[...scrapes and searches...]
Playlist created: '2010-09-25 Billboard 100' in your Spotify account!


If a song cannot be found on Spotify, it will be skipped and a message printed in the console.

## Security

- **Never share your `.env` file or credentials.**
- Add `.env` to your `.gitignore` before pushing the project to GitHub.

## License

MIT

---

**Enjoy your time-traveling Spotify playlist!**
