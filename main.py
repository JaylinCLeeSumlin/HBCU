from flask import Flask
from flask_restful import Api
from models import db
from school import School

app = Flask(__name__)
api = Api(app)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///database.db"
db.init_app(app)

api.add_resource(School, "/school/<int:school_id>")

if __name__ == "__main__":
    app.run(debug=True)