from flask import Flask, render_template
from random import sample

app = Flask(__name__)

COLORES = ["#2d6cdf", "#2fa36b", "#f0a202"]

estudiantes = ["Agustín Fuentes", "Antonia Rojas", "Benjamín Soto", "Camila Muñoz",
                "Catalina Vergara", "Cristóbal Araya", "Constanza Pino", "Diego Salazar",
                "Emilia Cortés", "Esteban Valdés", "Fernanda Riquelme", "Florencia Ortiz",
                "Gabriel Sepúlveda", "Ignacia Bravo", "Ignacio Herrera", "Isidora Fuenzalida",
                "Javiera Contreras", "Joaquín Espinoza", "Josefa Tapia", "Julieta Cárdenas",
                "Lucas Navarrete", "Magdalena Silva", "Martín Poblete", "Matías Godoy",
                "Maximiliano Lagos", "Mónica Aravena", "Nicolás Peña", "Paula Cifuentes",
                "Rodrigo Alarcón", "Sofía Miranda", "Tomás Quezada", "Valentina Toro",
                "Vicente Carrasco", "Amanda Gutiérrez", "Bastián Reyes", "Belén Sandoval",
                "Bruno Maldonado", "Clara Villalobos", "Damián Ossandón", "Elisa Cáceres",
                "Franco Zúñiga", "Gaspar Leiva", "Isabel Palma", "Julián Bustos",
                "Laura Yáñez", "León Guzmán", "Manuel Escobar", "Marcela Donoso",
                "Renata Figueroa", "Simón Correa", "Tamara Olivares", "Teresa Barría",
                "Uriel Mansilla", "Ximena Cabrera"]


def generar_sala(filas, columnas):
    total_puestos = filas * columnas

    if total_puestos <= len(estudiantes):
        asignados = sample(estudiantes, total_puestos)
    else:
        asignados = sample(estudiantes, len(estudiantes))
        asignados += ["Puesto libre"] * (total_puestos - len(estudiantes))

    sala = []
    contador = 0
    for f in range(filas):
        fila_actual = []
        for c in range(columnas):
            puesto = {
                "color": COLORES[contador % 3],
                "nombre": asignados[contador],
            }
            fila_actual.append(puesto)
            contador += 1
        sala.append(fila_actual)
    return sala


@app.route("/sala")
def sala_default():
    sala = generar_sala(4, 4)
    return render_template("sala.html", sala=sala, filas=4, columnas=4)


@app.route("/sala/<int:x>")
def sala_filas(x):
    sala = generar_sala(x, 4)
    return render_template("sala.html", sala=sala, filas=x, columnas=4)


@app.route("/sala/<int:x>/<int:y>")
def sala_filas_columnas(x, y):
    sala = generar_sala(x, y)
    return render_template("sala.html", sala=sala, filas=x, columnas=y)


if __name__ == "__main__":
    app.run(debug=True)