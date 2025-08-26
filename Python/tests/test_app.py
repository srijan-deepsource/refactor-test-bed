from Python.app import app
import os


def test_download(tmp_path, monkeypatch):
    """
    Tests the download endpoint to ensure it doesn't raise a RuntimeError.

    This test uses the `tmp_path` fixture to create a temporary file and
    the `monkeypatch` fixture to point the app's root path to the temporary
    directory. This ensures that the test is isolated and doesn't leave
    any files behind.
    """
    # Create a dummy file in the temporary directory provided by pytest
    dummy_file_path = tmp_path / 'your_file.pdf'
    dummy_file_path.write_text('test file')

    # Monkeypatch the app's root_path to the temporary directory
    monkeypatch.setattr(app, 'root_path', str(tmp_path))

    with app.test_client() as client:
        response = client.get('/download')
        assert response.status_code == 200
        assert response.headers['Content-Disposition'] == 'attachment; filename=custom_file_name.pdf'
