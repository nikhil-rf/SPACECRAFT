#!/usr/bin/env python3
"""
Test script for the YOLO backend
"""

import sys
import os

def test_imports():
    """Test if all required modules can be imported"""
    try:
        print("Testing imports...")
        import fastapi
        print("✅ FastAPI imported successfully")
        
        import uvicorn
        print("✅ Uvicorn imported successfully")
        
        import ultralytics
        print("✅ Ultralytics imported successfully")
        
        import cv2
        print("✅ OpenCV imported successfully")
        
        import numpy as np
        print("✅ NumPy imported successfully")
        
        from PIL import Image
        print("✅ Pillow imported successfully")
        
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_model_loading():
    """Test if the YOLO model can be loaded"""
    try:
        print("\nTesting model loading...")
        from ultralytics import YOLO
        
        model_path = "public/models/best.pt"
        if not os.path.exists(model_path):
            print(f"❌ Model file not found at: {model_path}")
            return False
            
        model = YOLO(model_path)
        print("✅ Model loaded successfully")
        print(f"✅ Model classes: {list(model.names.values())}")
        return True
    except Exception as e:
        print(f"❌ Model loading error: {e}")
        return False

def test_backend_startup():
    """Test if the FastAPI backend can start"""
    try:
        print("\nTesting backend startup...")
        import uvicorn
        from api.detect import app
        
        print("✅ FastAPI app created successfully")
        print("✅ Backend ready to start")
        return True
    except Exception as e:
        print(f"❌ Backend startup error: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Spacecraft AI Detection Backend")
    print("=" * 50)
    
    # Test imports
    imports_ok = test_imports()
    
    # Test model loading
    model_ok = test_model_loading()
    
    # Test backend
    backend_ok = test_backend_startup()
    
    print("\n" + "=" * 50)
    print("📊 Test Results:")
    print(f"Imports: {'✅ PASS' if imports_ok else '❌ FAIL'}")
    print(f"Model: {'✅ PASS' if model_ok else '❌ FAIL'}")
    print(f"Backend: {'✅ PASS' if backend_ok else '❌ FAIL'}")
    
    if imports_ok and model_ok and backend_ok:
        print("\n🎉 All tests passed! Backend is ready to run.")
        print("Run 'python api/detect.py' to start the backend.")
    else:
        print("\n⚠️ Some tests failed. Check the errors above.")
        print("The frontend will still work with fallback mode.") 