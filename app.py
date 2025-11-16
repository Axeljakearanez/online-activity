import sys
import os
from werkzeug.utils import secure_filename
from flask import Flask, render_template, request, redirect, url_for

# Allow importing from db folder
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "db"))
from db.dbhelper import getall, addrecord, deleterecord, getrecord, updaterecord

app = Flask(__name__)

# ==== IMAGE UPLOAD CONFIG ====
UPLOAD_FOLDER = "static/uploads"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif"}
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Create uploads folder if missing
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
# ==============================


# ==== ROUTES ====

@app.route("/", methods=["GET"])
def index():
    students = getall('students')
    return render_template('index.html', studentlist=students, student=None)


@app.route("/", methods=["POST"])
def save_student():
    idno = request.form['idno']
    lastname = request.form['lastname']
    firstname = request.form['firstname']
    course = request.form['course']
    level = request.form['level']
    file = request.files.get('imgInput')  # Must match name="imgInput" in form

    if not all([idno, lastname, firstname, course, level]):
        return "<script>alert('Please fill out all fields!'); window.location='/'</script>"

    existing = getrecord('students', idno=idno)
    filename = None

    # --- Handle Image Upload ---
    if file and allowed_file(file.filename):
        filename = secure_filename(f"{idno}_{file.filename}")
        file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

    # --- Update Existing Record ---
    if existing:
        old_image = existing[0].get('image') if 'image' in existing[0] else None
        if not filename:
            filename = old_image
        updaterecord('students',
                     idno=idno,
                     lastname=lastname,
                     firstname=firstname,
                     course=course,
                     level=level,
                     image=filename)
        print(f"✅ Updated student {idno}")

    # --- Add New Record ---
    else:
        addrecord('students',
                  idno=idno,
                  lastname=lastname,
                  firstname=firstname,
                  course=course,
                  level=level,
                  image=filename)
        print(f"✅ Added new student {idno}")

    return redirect(url_for('index'))


@app.route("/edit/<idno>")
def edit(idno):
    students = getall('students')
    student = getrecord('students', idno=idno)
    if not student:
        return redirect(url_for('index'))
    return render_template('index.html', studentlist=students, student=student[0])


@app.route("/delete/<idno>")
def delete(idno):
    deleterecord('students', idno=idno)
    return redirect(url_for('index'))


# ==== MAIN ====
if __name__ == "__main__":
    app.run(debug=True)
