from flask import Flask
import random
app = Flask(__name__)
facts_list = ["Elon Musk afirma que las redes sociales están diseñadas para mantenernos dentro de la plataforma, de modo que pasemos el mayor tiempo posible viendo contenidos.", 
            "Según un estudio realizado en 2018, más del 50% de las personas de entre 18 y 34 años se consideran dependientes de sus smartphones.", 
            "Las redes sociales tienen aspectos positivos y negativos, y debemos ser conscientes de ambos cuando utilicemos estas plataformas.", 
            "El estudio de la adicción tecnológica es una de las áreas más relevantes de la investigación científica moderna."]

@app.route("/")
def index():
    return f"<h1> Dependencias tecnológicas</h1> <a href='/random_fact'>¡Ver un dato aleatorio!</a>"

@app.route("/random_fact")
def hello_world():
    return f"<h1>{random.choice(facts_list)}</h1><a href='/'>Volver a la página principal</a>"

@app.route("/secret")
def cara_o_cruz():
    if random.randint(0, 1) == 0:
        return "<h1>¡Cara!</h1><a href='/'>Volver a la página principal</a>"
    else:
        return "<h1>¡Cruz!</h1><a href='/'>Volver a la página principal</a>"

app.run(debug=True)
