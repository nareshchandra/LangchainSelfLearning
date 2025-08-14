from dotenv import load_dotenv
from flask import Flask, request, jsonify, render_template
from ice_breaker import ice_break_with

load_dotenv()

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/process', methods=['POST'])
def process():
    name = request.form.get('name')
    summary = ice_break_with(name=name)
    return jsonify({"summary_and_facts": summary[0].to_Dict()})

# def ice_break_with(name):
#     # Dummy implementation, replace with your actual logic
#     class Summary:
#         def __init__(self, name):
#             self.name = name
#         def to_dict(self):
#             return {"summary": f"Hello, {self.name}!", "facts": ["Fact 1", "Fact 2"]}
#     return Summary(name)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')