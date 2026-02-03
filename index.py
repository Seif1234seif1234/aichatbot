from flask import Flask, jsonify, request, json
import numpy as np
from sentence_transformers import SentenceTransformer
import torch
from sentence_transformers import util

app = Flask(__name__)

model = SentenceTransformer('all-MiniLM-L6-v2')

data = np.load("backend py/data.npy", allow_pickle=True)
embeddings = torch.tensor(np.load("backend py/embeddings.npy"))


def chatbot(q):
    q_emb = model.encode(q, convert_to_tensor=True)
    cos_scores = util.cos_sim(q_emb, embeddings)
    idx = torch.argmax(cos_scores)
    return data[idx]
    







@app.route("/api/data", methods=['POST'])
def test():
    data = request.json
    print("AI:", chatbot(data["quest"]))
    return jsonify({"message": chatbot(data["quest"])})
if __name__ == "__main__":
    app.run(port=5000)