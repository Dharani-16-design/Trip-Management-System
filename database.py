import mysql.connector


def connect_database():

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="dharani",
        database="trip_management"
    )

    return connection