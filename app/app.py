from flask import Flask, jsonify, request, render_template
from pymongo import MongoClient
import os

app = Flask(__name__)

# Connect to MongoDB
mongo_url = os.environ.get('MONGO_URL', 'mongodb://localhost:27017/')
client = MongoClient(mongo_url)
db = client['dockerdb']
messages = db['messages']

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/add', methods=['POST'])
def add_message():
    data = request.get_json()
    messages.insert_one({'message': data['message']})
    return jsonify({'status': 'Message added successfully'})

@app.route('/messages', methods=['GET'])
def get_messages():
    all_messages = list(messages.find({}, {'_id': 0}))
    return jsonify(all_messages)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
