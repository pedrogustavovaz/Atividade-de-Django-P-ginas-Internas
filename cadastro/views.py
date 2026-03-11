from django.http import HttpResponse

def home(request):
    html = """
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>Home - Faculdade Limbus</title>
   <link rel="stylesheet" href="/static/style.css">
</head>
<body>
    <header>
        <h1>Faculdade Limbus - Encanadores Vivos</h1>
    </header>

    <main>
        <section class="intro">
            <p>Na Faculdade Limbus, nós, estudantes de encanamento, buscamos nos tornar profissionais de excelência na área. No entanto, com a crescente evolução dos robôs e o 
            surgimento de projetos de robôs encanadores, percebemos uma possível diminuição de oportunidades para profissionais humanos. Este projeto tem como objetivo 
            demonstrar a importância da atuação de encanadores vivos e humanos, evidenciando seu papel essencial na manutenção, reparo e inovação dentro do setor de encanamento.</p>
        </section>

        <nav>
            <ul>
                <li><a href="/projetos/">Projetos</a></li>
                <li><a href="/sobre/">Sobre</a></li>
                <li><a href="/contato/">Contato</a></li>
            </ul>
        </nav>
    </main>
</body>
</html>
    """
    return HttpResponse(html)

def contato (request):
    html = """
  <!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Contato - Faculdade Limbus</title>
    <link rel="stylesheet" href="/static/cantato.css">
</head>
<body>
    <header>
        <h1>Entre em Contato com a Gente</h1>
    </header>

    <main>
        <section class="contato-info">
            <ul>
                <li><strong>Email:</strong> LimbusInstituicao@educacaomaior.com.br</li>
                <li><strong>Telefone:</strong> 99 780012424</li>
                <li><strong>Instituição:</strong> Instituição de Ensino de Encanadores Limbus</li>
                <li><strong>Devs:</strong> Pedro Gustavo Vaz dos Santos</li>
            </ul>
        </section>

        <nav>
            <ul>
                <li><a href="/">Home</a></li>
                <li><a href="/projetos/">Projetos</a></li>
                <li><a href="/sobre/">Sobre</a></li>
            </ul>
        </nav>
    </main>
</body>
</html>
    """
    return HttpResponse(html)

def sobre(request):
    html = """
   <!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>Sobre - Faculdade Limbus</title>
    <link rel="stylesheet" href="/static/sobre.css">
</head>
<body>
    <header>
        <h1>Sobre o Projeto - Faculdade Limbus</h1>
    </header>

    <main>
        <section class="descricao">
            <h2>Explicação do Projeto</h2>
            <p>Na Faculdade Limbus, nosso projeto visa demonstrar a importância de encanadores humanos frente à crescente automação e robôs encanadores. Através de projetos práticos e simulações, mostramos que o conhecimento e a intervenção humana continuam essenciais para manutenção, reparos e inovação no setor de encanamento.</p>
        </section>

        <section class="equipe">
            <h2>Equipe</h2>
            <ul>
                <li>Pedro</li>
                <li>Sincalir</li>
                <li>Kromer</li>
                <li>Vergilius</li>
            </ul>
        </section>

        <nav>
            <ul>
                <li><a href="/">Home</a></li>
                <li><a href="/projetos/">Projetos</a></li>
                <li><a href="/contato/">Contato</a></li>
            </ul>
        </nav>
    </main>
</body>
</html>
    """
    return HttpResponse(html)

def projetos(request):
    html = """
   <!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>Projetos Secundários - Faculdade Limbus</title>
    <link rel="stylesheet" href="/static/projetos.css">
</head>
<body>
    <header>
        <h1>Projetos Secundários - Faculdade Limbus</h1>
    </header>

    <main>
        <section class="intro-projetos">
            <p>Esses são nossos projetos secundários que mostram a criatividade e a importância dos encanadores vivos em diferentes áreas do encanamento e manutenção.</p>
        </section>

        <section class="cards">
            <div class="card">
                <h2>Projeto 1: Sistema de Tubulação Inteligente</h2>
                <p>Um sistema que permite monitorar vazamentos e pressão de água em tempo real.</p>
            </div>

            <div class="card">
                <h2>Projeto 2: Robô Auxiliar de Encanamento</h2>
                <p>Protótipo de robô que ajuda na inspeção, mas reforça a necessidade de intervenção humana.</p>
            </div>

            <div class="card">
                <h2>Projeto 3: Aplicativo de Gestão de Serviços</h2>
                <p>App que organiza e agenda serviços de encanamento, aumentando a eficiência da equipe.</p>
            </div>
        </section>

        <nav>
            <ul>
                <li><a href="/">Home</a></li>
                <li><a href="/sobre/">Sobre</a></li>
                <li><a href="/contato/">Contato</a></li>
            </ul>
        </nav>
    </main>
</body>
</html>

    """
    return HttpResponse(html)