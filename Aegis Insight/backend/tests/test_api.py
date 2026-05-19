"""Test suite for Aegis Insight backend"""

import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture
def client():
    """Create test client"""
    return TestClient(app)


def test_health_check(client):
    """Test health endpoint"""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_root_endpoint(client):
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "Aegis Insight" in response.json()["message"]


def test_status_endpoint(client):
    """Test status endpoint"""
    response = client.get("/api/v1/status")
    assert response.status_code == 200
    assert response.json()["status"] == "operational"


class TestVideoUpload:
    """Video upload endpoint tests"""
    
    def test_upload_unsupported_format(self, client):
        """Test uploading unsupported file format"""
        # Would test with actual file upload
        pass
    
    def test_upload_valid_video(self, client):
        """Test uploading valid video"""
        # Would test with actual MP4/MOV file
        pass


class TestAnalysis:
    """Analysis endpoint tests"""
    
    def test_get_analysis_nonexistent(self, client):
        """Test getting analysis for non-existent clip"""
        response = client.get("/api/v1/analysis/nonexistent-id")
        assert response.status_code == 200  # For now returns mock data


class TestInsights:
    """Coaching insights endpoint tests"""
    
    def test_get_insights(self, client):
        """Test getting coaching insights"""
        response = client.get("/api/v1/insights/test-clip-id")
        assert response.status_code == 200


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
