# User Profile Card Generator

A simple Flask web application that accepts a name, bio, and HTTPS image URL, validates the information on the server, and displays a profile card from the server response.

## Features

- HTML form with name, bio, and image URL fields
- Sends JSON using a POST request to `/profile`
- Server-side validation for required fields
- Bio length limited to 300 characters
- Image URL must be a valid HTTPS URL
- Returns clear HTTP 400 error messages for invalid input
- Uses JavaScript `textContent` to display user text safely instead of treating it as HTML

## Requirements

- Python 3.9 or newer
- pip

## Setup and run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the Flask application:

   ```bash
   python app.py
   ```

5. Open this address in your browser:

   `http://127.0.0.1:5000`

## Test the application

### Valid submission
- Name: mamatha
- Bio: BTech student and aspiring software developer.
- Image URL: use a valid, publicly accessible HTTPS image URL.

The app should show a profile card using the JSON response from the Flask backend.

### Invalid submission
Try leaving a required field empty, entering a bio longer than 300 characters, or using an image URL beginning with `http://` instead of `https://`.

The server should return HTTP 400 with a clear error message.

### Safe text test
Enter this as the bio:

`<b>hi</b>`

The profile card should display the characters `<b>hi</b>` as text, not bold HTML.

## Screenshots for submission

After running the project, add screenshots showing:
1. A successful profile card after a valid submission.
2. An error message after an invalid submission.
3. The safe-text test showing `<b>hi</b>` as literal text.

Save them in a folder named `screenshots` and add them to this repository.

## Project endpoint

- `GET /` — displays the form
- `POST /profile` — validates JSON profile data and returns JSON
##Project Screenshots

1. Valid Submission

The application successfully generates a profile card with valid user details.

![Valid Submission](static/mamatha.png)

2. Invalid Submission

The application displays an error message when an invalid image URL is entered.

![Invalid Submission](invalid.png.jpeg)

3. HTML Safety Test

HTML entered in the bio field is displayed as plain text instead of being executed.

![HTML Safety Test](safe-text.png.jpeg)
##Project Features

- Profile card generation
- User input validation
- Flask backend integration
- Server-side input validation
- Error handling
- Safe text rendering

##Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript









