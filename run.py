import os
from dotenv import load_dotenv
from app import create_app

# Load environment variables from .env file
load_dotenv()

app = create_app(os.getenv('FLASK_ENV') or 'default')

if __name__ == '__main__':
    # Run the application
    # Note: Use Gunicorn in production
    app.run(
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 5000)),
        debug=app.config.get('DEBUG', False)
    )

