from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class SchoolModel(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    state = db.Column(db.String(100), nullable=False)
    city = db.Column(db.String(100), nullable=False)
    website = db.Column(db.String(100), nullable=True)
    type = db.Column(db.String(100), nullable=True)
    public = db.Column(db.String(100), nullable=True)

    def __repr__(self):
        return f"School(name={self.name}, city={self.city}, state={self.state})"