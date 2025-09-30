import pytest
import json
from src.app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_successful_login(client):
    """Test for successful login with correct credentials."""
    response = client.post('/login',
                           data=json.dumps(dict(email='test@example.com', password='password123')),
                           content_type='application/json')
    data = json.loads(response.data)
    assert response.status_code == 200
    assert data['message'] == 'Login successful'

def test_failed_login_incorrect_password(client):
    """Test for failed login with an incorrect password."""
    response = client.post('/login',
                           data=json.dumps(dict(email='test@example.com', password='wrongpassword')),
                           content_type='application/json')
    data = json.loads(response.data)
    assert response.status_code == 401
    assert data['error'] == 'Invalid credentials'

def test_failed_login_nonexistent_email(client):
    """Test for failed login with a non-existent email."""
    response = client.post('/login',
                           data=json.dumps(dict(email='nonexistent@example.com', password='password123')),
                           content_type='application/json')
    data = json.loads(response.data)
    assert response.status_code == 401
    assert data['error'] == 'Invalid credentials'

def test_failed_login_missing_email(client):
    """Test for failed login with a missing email."""
    response = client.post('/login',
                           data=json.dumps(dict(password='password123')),
                           content_type='application/json')
    data = json.loads(response.data)
    assert response.status_code == 400
    assert data['error'] == 'Email and password are required'

def test_failed_login_invalid_email_format(client):
    """Test for failed login with an invalid email format."""
    response = client.post('/login',
                           data=json.dumps(dict(email='not-an-email', password='password123')),
                           content_type='application/json')
    data = json.loads(response.data)
    assert response.status_code == 400
    assert data['error'] == 'Invalid email format'

def test_failed_login_missing_password(client):
    """Test for failed login with a missing password."""
    response = client.post('/login',
                           data=json.dumps(dict(email='test@example.com')),
                           content_type='application/json')
    data = json.loads(response.data)
    assert response.status_code == 400
    assert data['error'] == 'Email and password are required'