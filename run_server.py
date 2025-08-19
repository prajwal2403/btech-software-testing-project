"""
Simple server runner for testing
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'server'))

# Mock the cx_Oracle import since we don't have it installed
class MockCxOracle:
    def connect(self, *args, **kwargs):
        raise Exception("Oracle not available - using mock database")

sys.modules['cx_Oracle'] = MockCxOracle()

try:
    from server.main import app
    import uvicorn
    
    print("🚀 Starting Online Feedback Collection System API Server...")
    print("📍 Server will be available at: http://127.0.0.1:8000")
    print("📋 API Documentation: http://127.0.0.1:8000/docs")
    print("🔄 Using mock database for testing...")
    
    uvicorn.run(app, host="127.0.0.1", port=8000)
    
except ImportError as e:
    print(f"❌ Import Error: {e}")
    print("Please ensure all dependencies are installed:")
    print("pip install fastapi uvicorn sqlalchemy python-multipart")
except Exception as e:
    print(f"❌ Server Error: {e}")
