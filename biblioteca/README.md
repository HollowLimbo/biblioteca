
Aluno: Davi Barbosa de Souza
Matrícula: 202420154

- GitHub: https://github.com/HollowLimbo/biblioteca
- Docker Hub: https://hub.docker.com/r/hollowlimbos/biblioteca-web

Como rodar


       git clone https://github.com/HollowLimbo/biblioteca.git
       cd biblioteca
       copy .env.example .env        # Linux/Mac: cp .env.example .env
       docker compose up --build


Rotas: `/api/livros/`, `/api/leitores/`, `/api/emprestimos/`,
`/api/emprestimos/ativos/` e `/api/emprestimos/?status=DEVOLVIDO`.

imagens
    docker pull hollowlimbos/biblioteca-web:v1
