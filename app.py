from flask import Flask, render_template_string
import mysql.connector
import os

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "mysql-db"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "Pass@123"),
        database=os.getenv("DB_NAME", "mydb")
    )

@app.route('/')
def home():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM users")
        users = cursor.fetchall()

        cursor.close()
        conn.close()

        return render_template_string("""
        <html>
        <head>
            <title>Flask User Management</title>
            <style>
                body {
                    font-family: Arial;
                    background: #f2f2f2;
                    padding: 40px;
                }
                table {
                    border-collapse: collapse;
                    width: 80%;
                    margin: auto;
                    background: white;
                }
                th, td {
                    border: 1px solid #ddd;
                    padding: 12px;
                    text-align: center;
                }
                th {
                    background: #007bff;
                    color: white;
                }
                h1 {
                    text-align: center;
                }
            </style>
        </head>
        <body>
            <h1>Student Management Application</h1>

            <table>
                <tr>
                    <th>ID</th>
                    <th>Name</th>
                    <th>Contact</th>
                    <th>Address</th>
                </tr>

                {% for user in users %}
                <tr>
                    <td>{{ user.id }}</td>
                    <td>{{ user.name }}</td>
                    <td>{{ user.contact }}</td>
                    <td>{{ user.address }}</td>
                </tr>
                {% endfor %}
            </table>
        </body>
        </html>
        """, users=users)

    except Exception as e:
        return f"Database connection error: {str(e)}", 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
