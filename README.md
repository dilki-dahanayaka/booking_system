# Booking System

This is a simple booking system built using Flask and SQLite. The application allows users to view available services, sign up, log in, and book appointments for various services.

## Features

- **Homepage**: Displays a list of available services with descriptions and prices.
- **Login**: Allows users to log in to their accounts.
- **Signup**: Enables new users to create an account.
- **Booking**: Users can book appointments for services by providing their details.
- **Database Initialization**: Automatically initializes the database with default services if not already present.

## Project Structure

```
booking_system/
├── app.py                # Main application file
├── static/               # Static files (JavaScript, CSS, images)
│   ├── script.js         # JavaScript file for client-side logic
│   ├── css/              # CSS files for styling
│   │   └── style.css     # Main stylesheet
│   └── images/           # Images used in the application
├── templates/            # HTML templates for rendering pages
│   ├── index.html        # Homepage template
│   ├── login.html        # Login page template
│   └── signup.html       # Signup page template
└── database.db           # SQLite database file (auto-generated)
```

## Prerequisites

- Python 3.7 or higher
- Flask
- SQLite

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd booking_system
   ```

2. Install the required Python packages:
   ```bash
   pip install flask
   ```

3. Run the application:
   ```bash
   python app.py
   ```

4. Open your browser and navigate to:
   ```
   http://127.0.0.1:5000/
   ```

## Usage

1. **Homepage**: Browse the list of services.
2. **Signup**: Create an account by providing your username, email, and password.
3. **Login**: Log in to your account.
4. **Book a Service**: Select a service and provide your details to book an appointment.

## Database Initialization

The application automatically initializes the database (`database.db`) with the following tables:

- **services**: Stores information about available services.
- **bookings**: Stores booking details.

Default services are preloaded into the database.

## File Descriptions

- `app.py`: Contains the Flask application logic, routes, and database initialization.
- `static/script.js`: Placeholder for client-side JavaScript logic.
- `static/css/style.css`: Contains the styles for the application.
- `templates/index.html`: Displays the list of services.
- `templates/login.html`: Login page.
- `templates/signup.html`: Signup page.

## Future Improvements

- Add user authentication and session management.
- Implement a dashboard for users to view and manage their bookings.
- Enhance the UI with more interactive elements.
- Add email notifications for booking confirmations.

## License

This project is licensed under the MIT License. Feel free to use and modify it as needed.

---

Happy coding!