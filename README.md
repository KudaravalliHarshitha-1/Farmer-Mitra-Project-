# Farmer Mitra – Complete Demo Project

A beginner-friendly agriculture support portal with a green theme, bilingual labels, farmer login, separate pages, equipment booking requests, sample city-wise crop prices, godown directory, village service center cards, government scheme links, buyer marketplace, expense tracker, fertilizer overuse reminder, voice features and an SMS request demo.

## Run on Windows (PowerShell)
1. Extract the ZIP.
2. Open PowerShell in the folder that contains `app.py` and `requirements.txt`.
3. Run:
   ```powershell
   py -m pip install -r requirements.txt
   py app.py
   ```
4. Open `http://127.0.0.1:5000` in Chrome.

## Demo login
- Mobile: `9999999999`
- Password: `farmer123`

You can also register a new demo farmer from the login page.

## Included modules
- Farmer login and registration
- Dashboard with separate navigation pages
- English/Telugu navigation toggle and Telugu labels/content
- Weather information guidance (demo; live forecast needs a weather API key)
- City-wise market price table and comparison (illustrative demo prices; verify live mandi rates)
- 15 rental equipment types and booking request storage in SQLite
- Godown directory, capacity, availability, sample rent and map search links
- Village service center categories (RBK, CSC, Agriculture Service Centre, Digital Seva Centre)
- Government scheme links to official portals
- Buyer marketplace crop listings
- Expense manager with SQLite history and total
- Fertilizer overuse reminder based on values entered by the farmer (not a soil-science prescription)
- Browser voice playback and speech recognition where supported
- SMS request log (real SMS needs an SMS gateway account/API credentials)

## Important integration notes
This is a runnable local prototype. Weather values, market prices, rental rates and godown listings are sample/demo data and must be verified before real-world use. Real SMS delivery requires an SMS gateway and credentials. Voice recognition depends on browser/device support and microphone permission. For production deployment, change the Flask secret key, hash passwords, add validation/CSRF protection, and connect verified government/market/weather data sources.
