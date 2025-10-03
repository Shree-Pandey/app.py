# pip install flask
from flask import Flask, jsonify, request , make_response
import uuid
app = Flask(__name__)

businesses = [
    {
        "id":1,
        "name":"Costa",
        "town":"London",
        "rating":4,
        "review":[]
    },
    {
        "id":2,
        "name":"Costa",
        "town":"London",
        "rating":4,
        "review":[]
    },
    {
        "id":3,
        "name":"Costa",
        "town":"London",
        "rating":4,
        "review":[]
    }
]

@app.route('/business1', methods=['GET'])
def welcome():
    return jsonify({"message":"Welcome to business"})

@app.route('/business', methods=['GET'])
def getAllBusiness():
    return jsonify({"Business": businesses})

@app.route('/business/<int:biz_id>', methods=['GET'])
def getOneBusiness(biz_id):
    for biz in businesses:
        if biz["id"] == biz_id:
            return make_response(jsonify(biz), 200)
    else:
        return make_response(jsonify({"Error":"No business found"}), 404)

@app.route('/business', methods=['POST'])
def addBusiness():
    data = request.get_json()

    new_business = {
        "id":str(uuid.uuid4()),
        "name":data["name"],
        "town":data["town"],
        "rating":data.get("rating",0),
        "review":[]
    }
    businesses.append(new_business)
    return make_response(jsonify(new_business), 200)\
    
@app.route('/business/<int:biz_id>', methods=['DELETE'])
def deleteBusiness(biz_id): 
    for biz in businesses:
        if biz["id"] == biz_id:
            businesses.remove(biz) 
            return make_response(jsonify({"message":"Business removed"}),200)
    return make_response(jsonify({"error business not found"}), 404)    

if __name__ == '__main__':
    app.run(debug=True, port=5001)                   