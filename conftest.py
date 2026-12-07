import threading

import pytest
from werkzeug.serving import make_server

from app import app, init_db


@pytest.fixture(scope="session")
def base_url():
    init_db()
    server = make_server("127.0.0.1", 5055, app, threaded=True)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield "http://127.0.0.1:5055"
    server.shutdown()
