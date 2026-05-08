# Agriculture Voice Bot with Crop Prediction Using ML in Telugu

A Django-based web application that combines crop recommendation, OTP-based user registration, and a Telugu voice bot for agriculture-focused interaction.

## Highlights

- Crop prediction using a machine learning model trained on soil and climate inputs
- Telugu voice interaction for farmer-friendly crop recommendation
- User registration with OTP email verification
- Admin approval flow for user access
- Dataset visualization and model training pages

## Tech Stack

- Python
- Django
- Django REST Framework
- scikit-learn
- pandas
- matplotlib
- seaborn
- SpeechRecognition
- gTTS

## Project Structure

```text
.
|-- CODE/                       # Main Django application
|   |-- crop_predication_chatbot/
|   |-- home/
|   |-- admins/
|   |-- media/
|   |-- static/
|   |-- templates/
|   `-- requirements.txt
|-- ABSTRACT/                   # Supporting academic material
|-- BASE PAPER/                 # Reference paper
|-- DATABASE/                   # Local database backup folder
`-- DC027.../                   # Project report documents
```

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```powershell
cd CODE
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

3. Create `CODE/.env` from `CODE/.env.example` and update the values.
4. Apply migrations:

```powershell
python manage.py migrate
```

5. Start the development server:

```powershell
python manage.py runserver
```

6. Open `http://127.0.0.1:8000/`

## Environment Variables

The application reads configuration from `CODE/.env`.

```env
DJANGO_SECRET_KEY=replace-with-a-secure-secret-key
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@example.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=your-email@example.com
```

## Notes for Public Release

- Secrets and email credentials have been removed from source code.
- Generated files, local databases, cached files, and personal media are excluded with `.gitignore`.
- The repository is intended for academic and demonstration use. It is not production-hardened.
- Voice features may require microphone access and local audio dependencies such as `PyAudio`.

## Suggested Repository Topics

`django` `machine-learning` `crop-prediction` `voice-bot` `telugu` `agriculture` `speech-recognition`
