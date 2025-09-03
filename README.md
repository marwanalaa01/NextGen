# NextGen PC Supplies Store

## Overview
NextGen is a web-based e-commerce platform for PC supplies and accessories. It features a modern, responsive UI and a contact form that stores submissions in a MySQL database. The project uses Flask for the backend and standard web technologies for the frontend.

## Features
- Home page with product categories and banners
- Responsive navigation and mobile menu
- Main slider and categories slider (Swiper.js)
- Contact form with validation and database storage
- Testimonials and services sections
- Modern UI with Bootstrap 5 and custom styles

## Tech Stack
- **Backend:** Python (Flask)
- **Frontend:** HTML, CSS (Bootstrap 5, custom styles), JavaScript (Swiper.js)
- **Database:** MySQL

## Project Structure
```
NextGen/
├── app.py                # Flask backend
├── index.html            # Main HTML page
├── sqlproject.sql        # Database schema
├── assets/               # Images, icons, and SVGs
├── css/
│   ├── styles.css        # Custom styles
│   ├── bootstrap.min.css # Bootstrap CSS
│   └── all.min.css       # FontAwesome CSS
├── JS/
│   ├── main.js           # Custom JS (sliders, countdown)
│   ├── bootstrap.bundle.min.js
│   └── all.min.js        # FontAwesome JS
├── webfonts/             # Font files
└── bootstrap-5.3.5-dist/ # Bootstrap distribution
```

## Setup Instructions
1. **Install Python dependencies:**
   - Flask
   - mysql-connector-python

2. **Set up MySQL database:**
   - Run the SQL in `sqlproject.sql` to create the `E_Commerce` database and `contact` table.
   - Update `db_config` in `app.py` if your MySQL credentials differ.

3. **Run the Flask app:**
   ```powershell
   python app.py
   ```
   The app will be available at `http://127.0.0.1:5000/`.

## Usage
- Visit the home page to browse categories and offers.
- Use the contact form to send a message (stored in the database).

## Customization
- Add products, categories, or more pages by editing `index.html` and assets.
- Update styles in `css/styles.css`.
- Extend backend logic in `app.py`.

## License
This project is for educational/demo purposes. Please update with your own license if deploying commercially.

---
**NextGen Team**
