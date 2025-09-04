import pytest
import tempfile
import shutil
import os
from unittest.mock import Mock, patch
import json


@pytest.fixture
def temp_dir():
    """Create a temporary directory that gets cleaned up after the test."""
    temp_path = tempfile.mkdtemp()
    yield temp_path
    shutil.rmtree(temp_path, ignore_errors=True)


@pytest.fixture
def sample_geojson_feature():
    """Sample GeoJSON feature for testing."""
    return {
        "type": "Feature",
        "id": 1,
        "geometry": {
            "type": "Point",
            "coordinates": [100.0, 0.5]
        },
        "properties": {
            "name": "Sample Point"
        }
    }


@pytest.fixture
def sample_polygon_feature():
    """Sample polygon GeoJSON feature for testing."""
    return {
        "type": "Feature",
        "id": 2,
        "geometry": {
            "type": "Polygon",
            "coordinates": [[[100.0, 0.0], [101.0, 0.0], [101.0, 1.0], [100.0, 1.0], [100.0, 0.0]]]
        },
        "properties": {
            "area": "sample"
        }
    }


@pytest.fixture
def sample_vector_tile_data():
    """Sample vector tile data structure for testing."""
    return {
        "Gebaeudeflaeche": {
            "features": [
                {
                    "geometry": {
                        "type": "Point",
                        "coordinates": [2048, 2048]
                    },
                    "properties": {"name": "test"},
                    "id": 1
                }
            ]
        }
    }


@pytest.fixture
def mock_tile_coordinates():
    """Mock tile coordinates for testing."""
    return {
        "x": 17602,
        "y": 11333,
        "zoom": 15
    }


@pytest.fixture
def mock_requests_response():
    """Mock requests response object."""
    mock_response = Mock()
    mock_response.content = b'mock vector tile content'
    mock_response.status_code = 200
    return mock_response


@pytest.fixture
def create_test_file():
    """Factory fixture to create test files with specific content."""
    created_files = []
    
    def _create_file(filepath, content):
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w') as f:
            if isinstance(content, dict):
                json.dump(content, f)
            else:
                f.write(content)
        created_files.append(filepath)
        return filepath
    
    yield _create_file
    
    # Cleanup
    for filepath in created_files:
        try:
            os.remove(filepath)
        except (OSError, FileNotFoundError):
            pass


@pytest.fixture
def mock_environment_variables():
    """Mock environment variables for testing."""
    with patch.dict(os.environ, {
        'TEST_VAR': 'test_value',
        'DEBUG': 'False'
    }, clear=False):
        yield


@pytest.fixture(scope="session")
def test_constants():
    """Test constants that can be reused across tests."""
    return {
        'MVT_EXTENT': 4096,
        'DEFAULT_ZOOM': 15,
        'SAMPLE_LAT': 47.23,
        'SAMPLE_LON': 5.53
    }


@pytest.fixture
def captured_stdout(capsys):
    """Convenience fixture to capture stdout easily."""
    def _capture():
        return capsys.readouterr()
    return _capture


@pytest.fixture(autouse=True)
def reset_global_state():
    """Automatically reset any global state before each test."""
    yield
    # Add any global state cleanup here if needed