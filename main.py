#1st question
from flask import Flask

app = Flask(__name__)

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

@app.route('/prime_number/<number>')
def check_prime(number):
    try:
        num = int(number)
        result = is_prime(num)

        response = {
            "Number": num,
            "isPrime": result
        }

        return response

    except ValueError:
        return {
            "message": "Invalid number",
            "status": 400
        }, 400


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, use_reloader=True)


#2nd question
from flask import Flask
import mysql.connector

app = Flask(__name__)

def get_connection():
    return mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        database="flight_game",
        user="root",
        password="1234",
        autocommit=True
    )

@app.route('/airport/<icao>')
def get_airport(icao):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    sql = "SELECT name, municipality FROM airport WHERE ident = %s"
    cursor.execute(sql, (icao,))
    result = cursor.fetchone()

    if result:
        return {
            "ICAO": icao,
            "Name": result["name"],
            "Location": result["municipality"]
        }
    else:
        return {
            "message": "Airport not found",
            "status": 404
        }, 404


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)