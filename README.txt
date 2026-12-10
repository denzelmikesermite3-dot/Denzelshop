# Caveman Coffee Shop — Photo Extraction

The uploaded HTML contains 13 unique Unsplash image URLs.

## Download the actual image files
1. Keep this folder on a device with an internet connection.
2. Open a terminal/command prompt in this folder.
3. Run: `python download_photos.py`
4. The downloaded image files will appear in the `photos` folder.

The current execution environment could read the HTML but could not reach Unsplash,
so this package contains the extracted image source list and a downloader rather
than pretending the binary photos were downloaded.

## Files
- `image_sources.csv` — every unique image URL found in the HTML.
- `download_photos.py` — downloads the image files as `photo_01.jpg`, etc.
- `the_caveman_coffee_shop_html.html` — original uploaded HTML.
