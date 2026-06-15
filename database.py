import psycopg2


class DatabaseManager:

    def __init__(self):
        pass

    def start(self):
        connection = psycopg2.connect(
            host="localhost",
            database="bank_db",
            user="postgres",
            password="postgres",
            # port="5432", 
        )

        return connection
               
            




db_manager = DatabaseManager()
    


def connect():
    return db_manager.start()



