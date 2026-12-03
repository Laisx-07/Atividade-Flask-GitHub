from flask import Flask

LaisAlves = Flask(__name__)

@LaisAlves.route('/')
@LaisAlves.route('/ola')
def raiz():
    return 'Olá, Turma 2026!'

@LaisAlves.route('/contato')
def contato():
    return 'E-mail: alvesLais@exemplo.com'

@LaisAlves.route('/rota2')
def rota2():
    resposta = "<H3>Olá, Turma 2026!</H3>"
    resposta += "<H4>Sou a rota 2</H4>"
    return resposta

def saudacoes(nome):
    return f"Boa noite, {nome}! Tudo bem?"

if __name__ == '__main__':
    LaisAlves.run(port=7000)