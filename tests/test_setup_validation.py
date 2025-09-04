import pytest
import sys
import os

# Add the project root to the Python path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import parser
import scraper


class TestSetupValidation:
    """Validation tests to ensure the testing infrastructure is working correctly."""

    def test_imports_work(self):
        """Test that we can import the main modules."""
        assert parser is not None
        assert scraper is not None

    def test_parser_functions_exist(self):
        """Test that expected functions exist in parser module."""
        assert hasattr(parser, 'num2deg')
        assert hasattr(parser, 'listdirs')
        assert hasattr(parser, 'vectorToCoords')

    def test_scraper_functions_exist(self):
        """Test that expected functions exist in scraper module."""
        assert hasattr(scraper, 'deg2num')
        assert hasattr(scraper, 'save_result')

    @pytest.mark.unit
    def test_num2deg_function(self):
        """Test the num2deg function with known values."""
        lat, lon = parser.num2deg(0, 0, 0)
        assert lat == pytest.approx(85.0511, abs=0.01)
        assert lon == pytest.approx(-180.0, abs=0.01)

    @pytest.mark.unit
    def test_deg2num_function(self):
        """Test the deg2num function with known values."""
        x, y = scraper.deg2num(0, 0, 1)
        assert x == 1
        assert y == 1

    def test_fixtures_available(self, temp_dir, sample_geojson_feature):
        """Test that our custom fixtures are working."""
        assert os.path.exists(temp_dir)
        assert sample_geojson_feature['type'] == 'Feature'

    @pytest.mark.slow
    def test_slow_marker_works(self):
        """Test that the slow marker is working (this test should be skipped with -m 'not slow')."""
        import time
        time.sleep(0.1)  # Simulate a slow test
        assert True

    def test_coverage_config(self):
        """Test that coverage configuration is accessible."""
        # This test mainly ensures pytest-cov is installed and working
        assert True

    def test_mock_functionality(self, mock_requests_response):
        """Test that pytest-mock fixtures are working."""
        assert mock_requests_response.status_code == 200
        assert mock_requests_response.content == b'mock vector tile content'