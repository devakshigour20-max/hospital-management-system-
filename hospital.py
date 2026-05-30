import mysql.connector as ms

print("""
==============================
   KRISHNA HOSPITAL
==============================
""")

# Connection
cn = ms.connect(
    host="localhost",
    user="root",
    password="root"
)

cur = cn.cursor()

# Database
cur.execute("CREATE DATABASE IF NOT EXISTS hospital")
cur.execute("USE hospital")

# Tables
cur.execute("""
CREATE TABLE IF NOT EXISTS users(
username VARCHAR(30) PRIMARY KEY,
password VARCHAR(30)
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS doctors(
id INT PRIMARY KEY,
name VARCHAR(30),
specialization VARCHAR(30)
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS nurses(
id INT PRIMARY KEY,
name VARCHAR(30),
ward VARCHAR(30)
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS patients(
pid INT PRIMARY KEY,
name VARCHAR(30),
age INT,
city VARCHAR(30),
doctor VARCHAR(30)
)
""")

# -------------------------
# SIGNUP
# -------------------------
def signup():
    user = input("Enter Username: ")
    pwd = input("Enter Password: ")

    cur.execute(
        "INSERT INTO users VALUES(%s,%s)",
        (user, pwd)
    )

    cn.commit()

    print("Account Created Successfully")


# -------------------------
# LOGIN
# -------------------------
def login():

    user = input("Username: ")
    pwd = input("Password: ")

    cur.execute(
        "SELECT * FROM users WHERE username=%s AND password=%s",
        (user, pwd)
    )

    data = cur.fetchone()

    if data:

        print("Login Successful")

        while True:

            print("""
1. Doctor Management
2. Nurse Management
3. Patient Management
4. Logout
""")

            ch = int(input("Enter Choice: "))

            # ------------------
            # DOCTOR
            # ------------------
            if ch == 1:

                print("""
1. Add Doctor
2. Show Doctors
""")

                d = int(input("Choice: "))

                if d == 1:

                    did = int(input("Doctor ID: "))
                    name = input("Doctor Name: ")
                    sp = input("Specialization: ")

                    cur.execute(
                        "INSERT INTO doctors VALUES(%s,%s,%s)",
                        (did, name, sp)
                    )

                    cn.commit()

                    print("Doctor Added")

                elif d == 2:

                    cur.execute("SELECT * FROM doctors")

                    for i in cur.fetchall():
                        print(i)

            # ------------------
            # NURSE
            # ------------------
            elif ch == 2:

                print("""
1. Add Nurse
2. Show Nurses
""")

                n = int(input("Choice: "))

                if n == 1:

                    nid = int(input("Nurse ID: "))
                    name = input("Nurse Name: ")
                    ward = input("Ward: ")

                    cur.execute(
                        "INSERT INTO nurses VALUES(%s,%s,%s)",
                        (nid, name, ward)
                    )

                    cn.commit()

                    print("Nurse Added")

                elif n == 2:

                    cur.execute("SELECT * FROM nurses")

                    for i in cur.fetchall():
                        print(i)

            # ------------------
            # PATIENT
            # ------------------
            elif ch == 3:

                print("""
1. Admit Patient
2. Discharge Patient
3. Show Patients
""")

                p = int(input("Choice: "))

                if p == 1:

                    pid = int(input("Patient ID: "))
                    name = input("Patient Name: ")
                    age = int(input("Age: "))
                    city = input("City: ")
                    doctor = input("Doctor Name: ")

                    cur.execute(
                        "INSERT INTO patients VALUES(%s,%s,%s,%s,%s)",
                        (pid, name, age, city, doctor)
                    )

                    cn.commit()

                    print("Patient Admitted")

                elif p == 2:

                    pid = int(input("Patient ID: "))

                    cur.execute(
                        "DELETE FROM patients WHERE pid=%s",
                        (pid,)
                    )

                    cn.commit()

                    print("Patient Discharged")

                elif p == 3:

                    cur.execute("SELECT * FROM patients")

                    for i in cur.fetchall():
                        print(i)

            elif ch == 4:
                break

    else:
        print("Invalid Username or Password")

# -------------------------
# MAIN MENU
# -------------------------

while True:

    print("""
1. Signup
2. Login
3. Exit
""")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        signup()

    elif choice == 2:
        login()

    elif choice == 3:
        print("Thank You")
        break
