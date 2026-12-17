
import os
import time
from flask import Flask, Response, send_file

app = Flask(__name__)

# GENERATOR
def message_stream(messages):
    for msg in messages:
        yield msg


# WRAPPER / DECORATOR
def with_timer(delay=2):
    def wrapper(func):
        def inner(*args, **kwargs):
            for msg in func(*args, **kwargs):
                yield msg
                time.sleep(delay)
        return inner
    return wrapper


# MAIN FUNCTION
@with_timer(delay=2)
def show_messages():
    my_messages = [
        "Reach home safely and text me once you're there. ❤️",
        "Have some water.",
        "Go meet everyone.",
        "Freshen up and eat something nice.",
        "And yes, don't forget to take care of yourself. 🤍"
    ]

    yield from message_stream(my_messages)


# HOME PAGE
@app.route("/")
def home():
    return send_file("index.html")


# MESSAGE STREAM
@app.route("/messages")
def messages():
    def generate():
        for msg in show_messages():
            yield msg + "\n"

    return Response(generate(), mimetype="text/plain")


# SERVER
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
