from flask import Flask

from ddgs import DDGS

app = Flask(__name__)

@app.route("/")

def f():
  return "Welcome To KNI AI Work Space !")

@app.route("/ask/<q>")

def g(q):
  try:
    output = DDGS().text(q)
  except:
    if len(output) != 0:
      return output[0]
    else:
      return 'KNI failed , please try again !'

if __name__ == "__main__":
  app.run(host="0.0.0.0",port=1514,debug=True)
