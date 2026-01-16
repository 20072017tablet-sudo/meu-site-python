from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <h1>🚀 Meu Site Python AO VIVO!</h1>
    <p>Funcionando grátis na internet!</p>
    '''

if __name__ == '__main__':
    app.run(debug=True)
