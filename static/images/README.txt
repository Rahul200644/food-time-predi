OPTION A (default — no download needed):
  The background image is loaded from Unsplash CDN automatically.
  Requires internet when the website is open.

OPTION B (offline / custom image):
  1. Download any food image (JPG/PNG) and save it here as:
       static/images/food_bg.jpg
  2. In static/css/style.css, change the background-image line to:
       background-image: url('/static/images/food_bg.jpg');
  3. Remove the Unsplash URL line.
