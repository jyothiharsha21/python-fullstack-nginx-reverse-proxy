from flask import Flask,request,jsonify
from flask_cors import CORS
import mysql.connector

app=Flask(__name__)
CORS(app)

db=mysql.connector.connect(
    host="db",
    user="root",
    password="root123",
    database="employee_db"
)

@app.route("/employees",methods=["GET"])
def employees():

    cursor=db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM employees")
    data=cursor.fetchall()

    return jsonify(data)

@app.route("/employees",methods=["POST"])
def add():

    data=request.json

    cursor=db.cursor()

    cursor.execute(
        "INSERT INTO employees(name,email) VALUES(%s,%s)",
        (data["name"],data["email"])
    )

    db.commit()

    return jsonify({"message":"Employee Added"})

if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000)
