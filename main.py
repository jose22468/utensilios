from fastapi import FastAPI, Body

app=FastAPI()

productos = [
    {
    "codigo" : 1,
    "nombre" : "Esfero",
    "Valor" : 3500,
    "existencias" : 10
    },
    {
    "codigo" : 2,
    "nombre" : "cuaderno",
    "Valor" : 5000,
    "existencias" : 15,
    },
    {
    "codigo" : 3,
    "nombre" : "Lapiz",
    "Valor" : 200,
    "existencias" : 10
    }
]

@app.get('/')
def mensaje():
    return "Bienvenidos a FastAPI ingenireros de sistemas y computacion"

@app.get("/{nombre}/{codigo}")
def mensaje2(nombre:str,codigo:int):
    return f"Bienvenidos {nombre}, su codigo es {codigo}"

@app.get("/uno/")
def mensaje3(edad:int):
    return f"su edad es {edad}"

@app.get("/videojuego/")
def mensaje3(juego:str, version:int):
    return f"tu videojuego favorito es: {juego} y la edicion es {version}"

@app.get("/dos/{carrera}/{semestre}")
def mensaje2(carrera:str,semestre:int):
    return f"yo estudio {carrera}, y voy en el {semestre} semestre"

@app.get('/productos/{cod}')
def findProductos(cod:int):
    for prod in productos:
        if prod['codigo']==cod:
            return prod

@app.get('/productos/')
def findProductos2(nom:str):
    for prod in productos:
        if prod['nombre']==nom:
            return prod

@app.post('/productos2')
def createProducto(
    cod:int=Body(),
    nom:str=Body(),
    val:float=Body(),
    exi:int=Body()):
    productos.append({
        'codigo' : cod,
        'nombre' : nom,
        'valor' : val,
        'existencia' : exi,
    })
    return productos


@app.post('/productos')
def createProducto(cod:int,nom:str,val:float,exi:int):
    productos.append({
        'codigo' : cod,
        'nombre' : nom,
        'valor' : val,
        'existencia' : exi,
    })
    return productos

@app.put('/productos/{cod}')
def updateProductos(
    cod:int,
    nom:str=Body(),
    val:float=Body(),
    exi:int=Body()):
    for prod in productos:
        if prod['codigo']==cod:
            prod['nombre']==nom
            prod['valor']==val
            prod['existencias']==exi
    return productos

@app.delete('/productos/{cod}')
def deleteProductos(cod:int):
    for prod in productos:
        if prod['codigo']==cod:
            productos.remove(prod)
    return productos