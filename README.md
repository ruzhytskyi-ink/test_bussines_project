System disign:

Bussineses:
    -restourant bussines
    -car rental

Main information:
    1) Bussiness name
    2) Category
    3) Short description
    
    Overall rating:
        1) Profitability level (low/medium/high)
        2) Payback period
        3) Difficalty of start
    
    Key indicators:
        1) Startup capital
        2) Employees
        3) Monthly expenses
        4) Monthly income

    Additional information:
        1) What you need to get started
        2) Main risks

Interaction block:
    1) Budget
    2) Level of expirience (beginer/midle/proficient)

    Recomendations:
        1) Is the business suitable for the client?
        2) Description why suitable or don`t suitable.


Algorithm:
1. cd mkdir XXX -> create Dir "app_name_directoty"
2. python -m venv venv -> Creating of virtual environment
3. .\venv\Scripts\activate (if not work enter next command -> "Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process -> allow open venv")
5. pip install Flask -> instalation of web framework
6. pip install connexion -> instalation of specific micro-framwork to process HTTP requests
7. app.py -> create main project file and insert information 
8. /templates & index.html -> create directory for *.html files 
9. python app.py (start from IDE) -> to start web-server
10. swagger.yml -> creating of Swagger configuration (*.yml or *.json) - (plan of API) the file is responsible for the server configuration
11. import connexion to the app and write code to the app
12. bussineses.py -> return data from endpoint Bussineses




source: "https://realpython.com/flask-connexion-rest-api/"