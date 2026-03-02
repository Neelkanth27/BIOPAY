from flask import Flask, request, jsonify
from flask_cors import CORS

from arduino_connect import viewbalance, add_money, request_money, storeFP, registerUser

app = Flask(__name__)
CORS(app)  # This enables CORS for all routes and all domains

@app.route("/view-balance")
def op1():
    try:
        r = viewbalance()
        print(type(r),r)
        if r[0]:
            return {"msg":f'Your Balance is {r[1]}','code':200}
    except Exception as e:
        print(f'Exception {e}')
        return 'Some Error Occured'
    
@app.route("/add-money/<amount>/")
def op2(amount):
    try:
        r = add_money(float(amount))
        print(type(r),r)
        if r[0]:
            return {"msg":r[1],'code':200}
    except Exception as e:
        print(f'Exception {e}')
        return 'Some Error Occured'
    
@app.route("/request-money/<amount>")
def op3(amount):
    try:
        r = request_money(float(amount))
        print(type(r),r)
        if r[0]:
            return {"msg":r[1],'code':200}
    except Exception as e:
        print(f'Exception {e}')
        return 'Some Error Occured'
    
@app.route("/store-fp/<userid>")
def op4(userid):
    try:
        r = storeFP(int(userid))
        print(type(r),r)
        if r[0]:
            return {"msg":r[1],'code':200}
    except Exception as e:
        print(f'Exception {e}')
        return 'Some Error Occured'
    
@app.route('/register', methods=['POST'])
def register_route():
    data = request.get_json(force=True)
    username = data.get('username')
    password = data.get('password')
    email = data.get('email')
    mob = data.get('mob')
    bal = data.get('bal')

    if not all([username, password, email, mob, bal]):
        return jsonify({'msg': 'Missing required fields'}), 400

    success, msg = registerUser(username, password, email, mob, bal)
    return jsonify({'msg': msg}), 200 if success else 400

    
# @app.route("/view-balance")
# def viewBalance():
#     return viewbalance()
# @app.route("/view-balance")
# def viewBalance():
#     return viewbalance()
# @app.route("/view-balance")
# def viewBalance():
#     return viewbalance()