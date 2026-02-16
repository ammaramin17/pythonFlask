from flask import Flask,jsonify,request
app=Flask(__name__)
@app.route('/',methods=["GET"])
def home():
    # return "<h1> hello world! <h1>"
    data=request.args.get("data") 
    return jsonify(message=f"hello, world! {data}")
@app.route('/next')
def next():
    # return "<h1> hello world! <h1>" 
    return jsonify(message="hello, world next!")
