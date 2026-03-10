from app import create_app

app = create_app()

# This tells Vercel this is the WSGI application
# Vercel doesn't support WebSockets out-of-the-box easily without paid hobby plans,
# but the standard HTTP routes cover the core bot functionality.
