#!/usr/bin/env python3
"""
Test Oracle database connection
"""
import os
import oracledb
from dotenv import load_dotenv

load_dotenv()

def test_connection():
    try:
        user = os.getenv("ORACLE_USER", "system")
        password = os.getenv("ORACLE_PASSWORD", "system") 
        host = os.getenv("ORACLE_HOST", "localhost")
        port = os.getenv("ORACLE_PORT", "1521")
        service = os.getenv("ORACLE_SERVICE", "XE")
        
        print(f"Attempting to connect to Oracle...")
        print(f"User: {user}")
        print(f"Service: {service}")
        
        # Try local connection first (like SQL*Plus without host)
        try:
            print("Trying local connection...")
            connection = oracledb.connect(
                user=user,
                password=password,
                dsn=service
            )
            print("✓ Local connection successful!")
        except Exception as local_err:
            print(f"Local connection failed: {local_err}")
            print("Trying network connection...")
            connection = oracledb.connect(
                user=user,
                password=password,
                dsn=f"{host}:{port}/{service}"
            )
        
        print("✓ Direct oracledb connection successful!")
        
        # Test a simple query
        cursor = connection.cursor()
        cursor.execute("SELECT 'Hello from Oracle!' FROM DUAL")
        result = cursor.fetchone()
        print(f"✓ Query result: {result[0]}")
        
        cursor.close()
        connection.close()
        
        return True
        
    except Exception as e:
        print(f"✗ Connection failed: {e}")
        return False

if __name__ == "__main__":
    test_connection()
