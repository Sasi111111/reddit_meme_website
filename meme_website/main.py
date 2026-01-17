import requests,random
from flask import Flask,render_template,request
app = Flask(__name__)

@app.route('/',methods=['post','get'])
def fun1():
    result = request.form
    r=requests.get("https://meme-api.com/gimme")
    di=r.json()
    l=di['preview']
    image=random.choice(l)
         
    return render_template('index1.html',result=result,image=image)

app.run(debug=True)