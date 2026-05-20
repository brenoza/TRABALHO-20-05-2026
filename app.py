from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/contato')
def contato():
 nome="Gaby"
 return render_template('index.html', title='Página inicial', nome=nome)

@app.route('/usuario')
def usuario():
 usuario = {'Nome:' 'JV', 'email', 'joaoseumia@gmail.com'}
 return render_template('index.html', title='página inicial', usuario=usuario)

 if __name__ == '__main__':
    app.run() 

@app.route('/somar', defaults={"n1": "0", "n2": "0"})
@app.route('/somar/<int:n1>/<int:n2>')
def somar (n1, n2):
   resultado = n1 + n2
   return str(resultado)