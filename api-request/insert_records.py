from api_request import mock_fetch_data, fetch_data
import psycopg2

# mock_fetch_data()
# print(mock_fetch_data())

def connect_to_db():
    print ("Connecting to the PostgreSQL")
    try :
        conn= psycopg2.connect(
            host='db',
            port = 5432,
            dbname='db',
            user='db_user',
            password= 'db_password'
        )
        #print(conn)

        # add this to return conn when function is called
        return conn 
    except psycopg2.Error as e :
        print(f"Database connection failed: {e}")
        raise 

#connect_to_db()

def create_table(conn):
    print("Creating table if not exists....")
    try:
        cursor = conn.cursor()
        cursor.execute( """ 
            CREATE SCHEMA IF NOT EXISTS dev;
            CREATE TABLE IF NOT EXISTS dev.raw_weather_data (
                id  SERIAL PRIMARY KEY,
                city TEXT,
                temperature FLOAT,
                weather_description TEXT,
                wind_speed FLOAT,
                time TIMESTAMP,
                inserted_at TIMESTAMP DEFAULT NOW(),
                utc_offset TEXT       
            );
        """)
        conn.commit()
        print ("Table was created.")

    except psycopg2.Error as e:
        print(f"Failed to create table: {e}")
        raise




def insert_records(conn, data):
    print("Inserting weather data into the database...")
    try:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO dev.raw_weather_data(
                city,
                temperature,
                weather_description,
                wind_speed,
                time,
                inserted_at,
                utc_offset
            ) VALUES (%s, %s, %s, %s, %s, NOW(), %s );    
        """, (
            data['location']['name'],
            data['current']['temperature'],
            data['current']['weather_descriptions'][0],
            data['current']['wind_speed'],
            data['location']['localtime'],
            data['location']['utc_offset']
        ))
        conn.commit()
        print("Data successfully inserted")


    except psycopg2.Error as e:
        print(f"Error inserting data into the database: {e}")
        raise



def main ():
    try:
        # data = mock_fetch_data()
        data = fetch_data()
        conn = connect_to_db()
        create_table(conn)
        insert_records(conn, data)
    except Exception as e:
        print(f"An error occurred during execution: {e}")
    finally:
        if 'conn' in locals():
            conn.close()
            print("Database connection closed.")

main()