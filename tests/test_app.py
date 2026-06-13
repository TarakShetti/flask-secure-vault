import os
import pytest
from app import app, EncryptedDatabase

# A dummy database path for testing to avoid modifying production data
TEST_DB_PATH = "data/test_vault.db"

@pytest.fixture
def client():
    # Configure the app for testing
    app.config['TESTING'] = True
    
    # Temporarily replace the global db in app.py with a test instance
    import app as main_app
    test_db = EncryptedDatabase(db_name=TEST_DB_PATH)
    main_app.db = test_db
    
    with app.test_client() as client:
        yield client

    # Cleanup after test
    main_app.db.conn.close()
    if os.path.exists(TEST_DB_PATH):
        try:
            os.remove(TEST_DB_PATH)
        except PermissionError:
            pass

def test_generate_endpoint(client):
    """Test the /generate endpoint for password generation."""
    response = client.get('/generate')
    assert response.status_code == 200
    password = response.data.decode('utf-8')
    assert len(password) == 14
    
def test_encryption_logic():
    """Test the custom encryption layer (_transform and _untransform)."""
    test_db = EncryptedDatabase(db_name=TEST_DB_PATH)
    plaintext = "supersecret123"
    
    encrypted = test_db._transform(plaintext)
    assert encrypted != plaintext
    
    decrypted = test_db._untransform(encrypted)
    assert decrypted == plaintext
    
    # Cleanup
    test_db.conn.close()
    if os.path.exists(TEST_DB_PATH):
        try:
            os.remove(TEST_DB_PATH)
        except PermissionError:
            pass

def test_add_and_fetch_credentials(client):
    """Test adding a credential and fetching it from the UI."""
    response = client.post('/add', data={
        'service': 'GitHub',
        'username': 'testuser',
        'password': 'testpassword'
    }, follow_redirects=True)
    
    assert response.status_code == 200
    # Check if the service name appears in the rendered HTML
    assert b'Github' in response.data or b'GitHub' in response.data
