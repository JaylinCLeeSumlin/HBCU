from flask_restful import Resource, reqparse, fields, marshal_with, abort
from models import db, SchoolModel

school_post_args = reqparse.RequestParser()
school_post_args.add_argument("name", type=str, help="Missing school name", required=True)
school_post_args.add_argument("state", type=str, help="Missing school state", required=True)
school_post_args.add_argument("city", type=str, help="Missing school city", required=True)
school_post_args.add_argument("website", type=str, help="Missing school website")
school_post_args.add_argument("type", type=str, help="Missing school type (2- or 4-year)")
school_post_args.add_argument("public", type=str, help="Missing if school is public/private")

school_put_args = reqparse.RequestParser()
school_put_args.add_argument("name", type=str, help="Missing school name")
school_put_args.add_argument("state", type=str, help="Missing school state")
school_put_args.add_argument("city", type=str, help="Missing school city")
school_put_args.add_argument("website", type=str, help="Missing school website")
school_put_args.add_argument("type", type=str, help="Missing school type (2- or 4-year)")
school_put_args.add_argument("public", type=str, help="Missing if school is public/private")

resource_fields = {
    "id": fields.Integer,
    "name": fields.String,
    "state": fields.String,
    "city": fields.String,
    "website": fields.String,
    "type": fields.String,
    "public": fields.String
}

class School(Resource):
    @marshal_with(resource_fields)
    def get(self, school_id):
        result = SchoolModel.query.filter_by(id=school_id).first()
        if not result:
            abort(404, message="School not found")
        return result
    
    @marshal_with(resource_fields)
    def post(self, school_id):
        args = school_post_args.parse_args()

        existing_school = SchoolModel.query.filter_by(id=school_id).first()
        if existing_school:
            abort(409, message="Id {school_id} already taken")

        school = SchoolModel(id=school_id, name=args["name"], state=args["state"], city=args["city"], website=args["website"], type=args["type"], public=args["public"])
        db.session.add(school)
        db.session.commit()
        return school, 201
    
    @marshal_with(resource_fields)
    def put(self, school_id):
        args = school_put_args.parse_args()

        result = SchoolModel.query.filter_by(id=school_id).first()
        if not result:
            abort(404, message="School not found, cannot update")

        for key, value in args.items():
            if value is not None:
                setattr(result, key, value)

        db.session.commit()
        return result, 200
    
    def delete(self, school_id):
        result = SchoolModel.query.filter_by(id=school_id).first()

        if not result:
            abort(404, message="School not found")
            
        db.session.delete(result)
        db.session.commit()
        return "", 204