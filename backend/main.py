from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI() #Essa variável representa a aplicação FastAPI

app.mount(
    "/static", #URL que será usada para acessar os arquivos estáticos
    StaticFiles(directory="frontend/static"), #Diretório onde estão os arquivos estáticos
    name="static" #Nome do ponto de montagem
)

templates = Jinja2Templates(directory="frontend/templates") #Diretório onde estão os templates HTML

@app.get("/") #decorator/Quando alguém acessar / usando GET, execute a função logo abaixo.
def home(request: Request): #recebemos uma requisição do navegador.
    return templates.TemplateResponse(
        request=request,#Passamos a requisição para o template, para que ele possa acessar informações da requisição.
        name="index.html", #Nome do arquivo HTML que será renderizado
        context={"request": request} #Passamos a requisição para o template, para que ele possa acessar informações da requisição.
    )