from flask import Flask,jsonify,request,make_response
import re
from data import data

app=Flask(__name__)

@app.route('/no_content')
def no_content():
    return("No Content Found",204)

@app.route('/exp')
def index_explicit():
    response=make_response("<h1>Hello, World!</h1>")
    response.status_code=200
    return response

@app.route("/data")
def get_data():
    try:
        if data and len(data) > 0:
            return {"message": f"Data of length {len(data)} found"}
        else:
            return {"message": "Data is empty"}, 500
    except NameError:
        return {"message": "Data not found"}, 404

@app.route("/name_search")
def name_search():
    name=request.args.get('q')
    if (name == None):
        return({"message":"q is missing"},400)
    elif name=="" or name.isdigit():
        return({"message":"invalid input parameter"},422)
    for obj in data:
        if obj['first_name'].lower()==name.lower():
            person_details=obj
            return({"message":person_details},200)
    return({"message":"name not found"},404)

@app.get('/count')
def count():
    try:
        return {"message": f"Data count: {len(data)}"}, 200
    except NameError:
        return {"message": "Data not found"}, 404

@app.get('/person/<uuid:unique_identifier>')
def find_by_uuid(unique_identifier):
    id_input=str(unique_identifier)
    try:
        for obj in data:
            if obj["id"]==id_input:
                person_details=obj
                return({"message":person_details},200)
        return({"message":"name not found"},404)
    except:
        return({"message":"invalid uuid"},404)

@app.delete('/person/<uuid:unique_identifier>')
def delete_by_uuid(unique_identifier):
    id_input=str(unique_identifier)
    try:
        i=0
        for obj in data:
            if obj["id"]==id_input:
                del data[i]
                return({"message":f"{id_input} deleted successfully!,data now {len(data)}"},200)
            i=i+1
        return({"message":"name not found"},404)
    except:
        return({"message":"invalid uuid"},404)

@app.post('/person')
def add_by_uuid():
    details=request.get_json()
    if not details:
        return ({"message":"No data submitted"},422)
    else:
        data.append(details)
        return ({"message": f"you added {details['id']} successfully!"}, 200)

@app.errorhandler(404)
def api_not_found(error):
    return({"message":"API not found"},404)
