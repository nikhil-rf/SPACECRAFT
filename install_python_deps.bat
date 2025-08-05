@echo off
echo Installing Python dependencies for Spacecraft AI Detection System...
echo.

cd api

echo Installing FastAPI and Uvicorn...
pip install fastapi uvicorn python-multipart

echo.
echo Installing Pillow...
pip install pillow

echo.
echo Installing OpenCV...
pip install opencv-python

echo.
echo Installing NumPy (with fallback)...
pip install numpy
if errorlevel 1 (
    echo NumPy installation failed, trying alternative...
    pip install --upgrade pip setuptools wheel
    pip install numpy
)

echo.
echo Installing Ultralytics...
pip install ultralytics

echo.
echo Installation complete!
echo.
echo If you see any errors above, the application will still work with fallback mode.
echo.
pause 