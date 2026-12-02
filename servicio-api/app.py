import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.get('/')
def raiz():
    return jsonify(servicio='api', nube=os.getenv('NUBE', 'desconocida'), estado='ok')

@app.get('/salud')
def salud():
    return jsonify(estado='saludable')

@app.after_request
def cors(resp):
    resp.headers['Access-Control-Allow-Origin'] = '*'
    return resp
