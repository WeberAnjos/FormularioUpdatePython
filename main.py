from flask import Flask, request, render_template, redirect, url_for
import dados

biblioteca = dados.carregar_do_arquivo()

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return render_template('index.html', biblioteca=biblioteca)

@app.route("/api/livros", methods=['GET', 'POST'])
@app.route("/api/livros/<isbn>", methods=['GET', 'DELETE', 'PUT'])
def livros_func(isbn=None):
    if request.method == 'GET':
        if isbn:
            resultados = [l for l in biblioteca if isbn == l['isbn']]
            if resultados:
                return resultados
            else:
                return "Nenhum livro encontrado"
        return biblioteca
        
    elif request.method == 'POST':
        novo_livro = request.get_json()
        biblioteca.append(novo_livro)
        dados.salvar_no_arquivo(biblioteca)
        return "Livro salvo", 201

    elif request.method == 'DELETE':
        if isbn:
            for l in biblioteca:
                if isbn == l['isbn']:
                    biblioteca.remove(l)
                    dados.salvar_no_arquivo(biblioteca)
                    return "livro apagado"
            else:
                return "Nenhum livro encontrado"
        else:
            return "Solicitação Inválida"
    
    elif request.method == 'PUT':
        dados_atualizados = request.get_json()
        
        for livro in biblioteca:
            if livro['isbn'] == isbn:
                livro.update(dados_atualizados)
                dados.salvar_no_arquivo(biblioteca)
                return "Livro atualizado com sucesso"
                
        return {"erro": "Nenhum livro encontrado"}, 404
    
def deletar_livro(isbn):
    biblioteca = dados.carregar_do_arquivo()
    for l in biblioteca:
        if l['isbn'] == isbn:
            biblioteca.remove(l)
            dados.salvar_no_arquivo(biblioteca)
            return True
    return False


@app.route('/biblioteca/criar', methods=["GET", "POST"])
def criar_livro():
    if request.method == "POST":
        novo_livro = {
            "isbn": request.form.get("isbn"),
            "titulo": request.form.get("titulo"),
            "autor": request.form.get("autor"),
            "genero": request.form.get("genero"),
            "ano_publicacao": request.form.get("ano_publicacao"),
            "editora": request.form.get("editora"),
            "paginas": request.form.get("paginas"),
            "status": request.form.get("status"), 
            "localizacao": request.form.get("localizacao")
        }
        for l in biblioteca:
            if l['isbn'] == novo_livro['isbn']:
                return ("Livro ja cadastrado")
        biblioteca.append(novo_livro)
        dados.salvar_no_arquivo(biblioteca)
        return redirect(url_for('interface_web'))
    else:
        return render_template('criar_livro.html')











@app.route('/biblioteca', methods=['GET', 'POST'])
def interface_web():
    if request.method == "POST":
        acao = request.form.get('acao')
        if acao == 'deletar':
            isbn = request.form.get('isbn')
            response = deletar_livro(isbn)
            if response == True:
                biblioteca = dados.carregar_do_arquivo()
                return render_template('index.html', biblioteca=biblioteca)
            else:
                return "Livro não encontrado", 404

        if acao == 'alterar':     
            isbn = request.form.get('isbn') 
            voltar = alterarLivro()
            if voltar == True:
                biblioteca = dados.carregar_do_arquivo()
                return render_template('index.html', biblioteca=biblioteca)
            else:
                return "Livro não encontrado", 404
            
    biblioteca = dados.carregar_do_arquivo()
    return render_template('index.html', biblioteca=biblioteca)


@app.route('/biblioteca/alterar/<isbn>', methods=["GET", "POST"])
def alterarLivro(isbn):
    biblioteca = dados.carregar_do_arquivo()
    livro_atual = None

    for livro in biblioteca:
        if livro['isbn'] == isbn:
            livro_atual = livro
        break
    
    if not livro_atual:
        return "Livro não encontrado", 404

    if request.method == "POST":
        livro_atual.update({
            "isbn": request.form.get("isbnA"),
            "titulo": request.form.get("tituloA"),
            "autor": request.form.get("autorA"),
            "genero": request.form.get("generoA"),
            "ano_publicacao": request.form.get("ano_publicacaoA"),
            "editora": request.form.get("editoraA"),
            "paginas": request.form.get("paginasA"),
            "status": request.form.get("statusA"),
            "localizacao": request.form.get("localizacaoA")
        })
        dados.salvar_no_arquivo(biblioteca)
        return render_template('index.html', biblioteca=biblioteca)

    return render_template('alterar_livro.html', livro=livro_atual)










if __name__ == '__main__':
    app.run(debug=True)