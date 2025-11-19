#!/bin/bash

# Check if venv active
if [[ "$VIRTUAL_ENV" == "" ]]; then
  echo "❌ Virtual environment is NOT activated."
  echo "➡ Please activate your venv first:"
  echo "    source .playpy/bin/activate"
  exit 1
fi

echo "🎯 Setting up Playwright + Pytest in active venv..."

echo "➡ Upgrading pip..."
pip install --upgrade pip

echo "➡ Installing pytest + pytest-playwright..."
pip install pytest pytest-playwright

echo "➡ Installing Playwright browsers..."
playwright install

#for allure reporting 
pip install allure-pytest

#for running sample app
pip install flask 

# Parallel API test execution
#update pytest.ini
pip install pytest-xdist

echo "➡ Creating project structure..."
mkdir -p tests pages fixtures config utils

echo "➡ Creating pytest.ini..."
echo "Updating pytest.ini with parallel config..."

cat > pytest.ini <<EOF
[pytest]
addopts = -n auto --dist=loadfile

markers =
    api: API tests
    ui: UI tests
    smoke: Smoke tests
    regression: Regression tests
EOF

echo "pytest.ini updated!"


echo "➡ Creating sample test..."
cat <<EOL > tests/test_sample.py
def test_open_google(page):
    page.goto("https://google.com")
    page.get_by_role("textbox", name="Search").fill("Playwright Python")
    page.keyboard.press("Enter")
EOL

echo "Starting sample Flask app..."
python sample-app/app.py &

echo "🎉 Setup complete!"
echo "Run tests with:"
echo "    pytest -s"

