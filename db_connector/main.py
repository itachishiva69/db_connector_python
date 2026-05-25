import logging
import  psycopg2
import os
from datetime import datetime

os.makedirs("logs",exist_ok=True)

now = datetime.now().strftime("%Y-%m-%d;%H:%M%p")

logging.basicConfig(
    level = logging.INFO,
    filename = f"logs/connector_logs.log",
    format = "%(levelname)s %(asctime)s %(message)s",
    datefmt = "%Y-%m-%d %I:%M:%S %p"
)

def connector():

    logging.info("Application Started")

    # getting database credentials
    host = input("Enter host name\n")
    port = int(input("Enter port number\n"))
    database = input("Enter database name\n")
    user = input("Enter user name\n")
    password = input("Enter password\n")
    try :
        conn = psycopg2.connect(
            host = host,
            port = port,
            database = database,
            user = user,
            password = password
        )
        logging.info("Database connection established")
        return conn
    except Exception as e:
        logging.exception(f"Application got an Error {e}")


def run ():
    connector()

if __name__ == "__main__":
    run()