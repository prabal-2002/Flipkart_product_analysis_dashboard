
import mysql.connector
import streamlit as st


def get_connection(username, password):
    try:
        # Read Railway credentials from Streamlit secrets.
        # If unavailable, use local MySQL settings.
        config = st.secrets.get("mysql", {})

        connection = mysql.connector.connect(
            host=config.get("host", "localhost"),
            port=int(config.get("port", 3306)),
            user=config.get("user", username),
            password=config.get("password", password),
            database=config.get("database", "flipkart_analytics")
        )

        return connection

    except mysql.connector.Error as e:
        st.error(f"MySQL connection failed: {e}")
        return None

    except Exception as e:
        st.error(f"Configuration error: {e}")
        return None
