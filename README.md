# Playwright-Pytest-Framework

A clean and scalable Playwright + Pytest automation framework designed for UI and API automation with reusable fixtures, page objects, parallel execution, and built-in Allure reporting.

---

## 🚀 Features

- Playwright automation with Python  
- Pytest fixtures & modular design  
- Page Object Model (POM)  
- UI + API testing support  
- Parallel execution  
- **Allure reporting integrated**  
- Downloads, uploads & test utilities  
- Easy environment setup  
- Ready for CI/CD

---

## 🛠 Environment Setup

Run the following two commands to fully set up the environment:

```
source activate_env.sh
bash setup.sh
```

This automatically installs dependencies, Playwright browsers, and environment configurations.

---

## 📁 Project Structure

```
playwright-pytest-demo/
│
├── config/
├── fixtures/
├── pages/
├── tests/
├── utils/
├── downloads/
├── uploads/
├── images/
│   ├── image1.png
│   ├── image2.png
│   └── image3.png
├── allure-results/
├── conftest.py
├── pytest.ini
├── activate_env.sh
├── setup.sh
├── show_report.sh
├── sample.txt
└── README.md
```

---

## 📸 Screenshots

![Image 1](images/image1.png)  
![Image 2](images/image2.png)  
![Image 3](images/image3.png)

---

## 🧪 Running Tests

### Run all tests
```
pytest
```

### Run tests in parallel  
```
pytest -n 3
```

### Run tests with Allure results
```
pytest --alluredir=allure-results
```

---

## 📊 Allure Reporting

Generate or view the Allure report:

```
allure serve allure-results
```

OR

```
allure generate allure-results --clean -o allure-report
allure open allure-report
```

You can also use the helper script:

```
bash show_report.sh
```

---


