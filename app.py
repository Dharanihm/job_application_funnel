from flask import Flask, render_template, request, redirect
import sqlite3


app = Flask(__name__)


def get_db():

    conn = sqlite3.connect("database.db")

    return conn



def create_table():

    conn = get_db()

    cursor = conn.cursor()


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS applications(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        candidate TEXT,

        role TEXT,

        status TEXT

    )
    """)


    conn.commit()

    conn.close()



@app.route("/")
def home():


    conn = get_db()

    cursor = conn.cursor()


    cursor.execute("""
    SELECT status, COUNT(*)
    FROM applications
    GROUP BY status
    """)


    result = cursor.fetchall()


    statuses=[]

    counts=[]


    for row in result:

        statuses.append(row[0])

        counts.append(row[1])


    return render_template(
        "index.html",
        statuses=statuses,
        counts=counts
    )



@app.route("/add", methods=["GET","POST"])
def add():


    if request.method=="POST":


        candidate=request.form["candidate"]

        role=request.form["role"]

        status=request.form["status"]


        conn=get_db()

        cursor=conn.cursor()



        cursor.execute("""
        INSERT INTO applications(candidate,role,status)

        VALUES(?,?,?)

        """,
        (candidate,role,status)
        )


        conn.commit()

        conn.close()


        return redirect("/")



    return render_template("add_application.html")




if __name__=="__main__":

    create_table()

    app.run(host="0.0.0.0", port=5000)  