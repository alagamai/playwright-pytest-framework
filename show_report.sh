pytest#!/bin/bash
source .playpy/bin/activate

rm -rf allure-results

# pytest  -vv -m api --alluredir=allure-results
pytest  -vv  --alluredir=allure-results
# pytest  -vv -m "api or ui" --alluredir=allure-results

allure serve allure-results

