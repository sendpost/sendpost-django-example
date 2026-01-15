# SendPost Django Example

A Django application example demonstrating how to send emails using the SendPost API.

## Prerequisites

- Python 3.8+
- Django 4.2+
- SendPost Sub-Account API Key

## Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/sendpost/sendpost-django-example.git
   cd sendpost-django-example
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env and add your SendPost API key
   ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Start the development server**
   ```bash
   python manage.py runserver
   ```

7. **Test the API**
   ```bash
   curl -X POST http://localhost:8000/api/send-email/ \
     -H "Content-Type: application/json" \
     -d '{
       "to": "recipient@example.com",
       "subject": "Hello from Django",
       "htmlBody": "<h1>Hello World!</h1><p>This email was sent from Django.</p>"
     }'
   ```

## Project Structure

```
django/
├── manage.py
├── requirements.txt
├── .env.example
├── sendpost_example/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── emails/
    ├── __init__.py
    ├── services.py
    ├── views.py
    └── urls.py
```

## API Endpoints

### POST /api/send-email/

Send an email using SendPost.

**Request Body:**
```json
{
  "to": "recipient@example.com",
  "subject": "Email Subject",
  "htmlBody": "<h1>HTML content</h1>",
  "textBody": "Plain text content (optional)"
}
```

**Response:**
```json
{
  "success": true,
  "messageId": "msg_xxx"
}
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `SENDPOST_API_KEY` | Your SendPost Sub-Account API Key | Required |
| `SENDPOST_FROM_EMAIL` | Default sender email | `hello@playwithsendpost.io` |
| `SENDPOST_FROM_NAME` | Default sender name | `SendPost` |
| `DEBUG` | Django debug mode | `True` |
| `SECRET_KEY` | Django secret key | Auto-generated |

## Documentation

- [SendPost Documentation](https://sendpost.io/docs)
- [Django Documentation](https://docs.djangoproject.com/)
- [SendPost Python SDK](https://github.com/sendpost/sendpost-python-sdk)

## License

MIT
