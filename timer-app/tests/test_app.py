import pytest
from api import index

@pytest.fixture
def client():
    index.app.config['TESTING'] = True
    with index.app.test_client() as client:
        # Reset state before each test
        index.is_running = False
        index.start_time = None
        yield client

def test_home(client):
    """Test the home page."""
    rv = client.get('/')
    assert rv.status_code == 200
    assert b'Welcome to the Timer App!' in rv.data

def test_timer_start(client):
    """Test starting the timer."""
    rv = client.get('/api/timer/start')
    assert rv.status_code == 200
    json_data = rv.get_json()
    assert json_data['status'] == 'Timer started'

def test_timer_status_running(client):
    """Test the status of a running timer."""
    client.get('/api/timer/start')
    rv = client.get('/api/timer/status')
    assert rv.status_code == 200
    json_data = rv.get_json()
    assert json_data['status'] == 'Timer is running'
    assert 'elapsed_time' in json_data

def test_timer_stop(client):
    """Test stopping the timer."""
    client.get('/api/timer/start')
    rv = client.get('/api/timer/stop')
    assert rv.status_code == 200
    json_data = rv.get_json()
    assert json_data['status'] == 'Timer stopped'

def test_timer_status_stopped(client):
    """Test the status of a stopped timer."""
    client.get('/api/timer/start')
    client.get('/api/timer/stop')
    rv = client.get('/api/timer/status')
    assert rv.status_code == 200
    json_data = rv.get_json()
    assert json_data['status'] == 'Timer is not running'

def test_timer_start_already_running(client):
    """Test starting the timer when it is already running."""
    client.get('/api/timer/start')
    rv = client.get('/api/timer/start')
    assert rv.status_code == 200
    json_data = rv.get_json()
    assert json_data['status'] == 'Timer is already running'

def test_timer_stop_not_running(client):
    """Test stopping the timer when it is not running."""
    rv = client.get('/api/timer/stop')
    assert rv.status_code == 200
    json_data = rv.get_json()
    assert json_data['status'] == 'Timer is not running'
