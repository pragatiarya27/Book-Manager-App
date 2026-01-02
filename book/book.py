# ...existing code...
from flask import Flask
from flask import render_template
from flask import request
import os
from flask_sqlalchemy import SQLAlchemy
from flask import redirect

project_file=os.path.dirname(os.path.abspath(__file__))
database_file="sqlite:///{}".format(os.path.join(project_file,"database.db"))

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"]=database_file
db = SQLAlchemy(app)

class Book(db.Model):
    title=db.Column(db.String(80),unique=True,nullable=False,primary_key=True)
    def __repr__(self):

        return "<Title:{}>".format(self.title)

@app.route('/', methods=["GET","POST"])
def home():
    try:
        if request.form:
            book=Book(title=request.form.get("title"))
            print(book)
            db.session.add(book)
            db.session.commit()
    except Exception as e:
            print("Failed to add Book")
            print(e)
    books=Book.query.all()
    print(books)
    return render_template('home.html',books=books)
@app.route('/update',methods=["POST"])
def update_book():
    try:
        newtitle=request.form.get("newtitle")
        oldtitle=request.form.get("oldtitle")
        book=Book.query.filter_by(title=oldtitle).first()
        book.title = newtitle
        db.session.commit()
    except Exception as e:
        print("Failed to update Book")
        print(e)
    return redirect("/")
@app.route("/delete",methods=["POST"])
def delete_book():
    try:
        title=request.form.get("title")
        book=Book.query.filter_by(title=title).first()
        db.session.delete(book)
        db.session.commit()
    except Exception as e:
        print("Failed to delete Book")
        print(e)
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
# ...existing code...
