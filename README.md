# Student Grade Manager

Aplicacao de linha de comando em Python para cadastrar estudantes, registrar notas e acompanhar o desempenho da turma. Os dados ficam salvos localmente em JSON, e a lista de estudantes pode ser exportada para CSV.

## Funcionalidades

- Cadastro de estudantes, sem nomes vazios ou duplicados.
- Registro de notas entre **0 e 20**.
- Calculo da media e situacao de cada estudante. A media minima para aprovacao e **10**.
- Listagem dos estudantes e suas medias.
- Ranking por media, da maior para a menor.
- Estatisticas da turma: media e mediana das medias individuais, desvio-padrao populacional e taxa de aprovacao.
- Exportacao dos estudantes para um arquivo CSV separado por ponto e virgula.
- Persistencia dos dados em `students.json` ao selecionar a opcao de sair.

## Requisitos

- Python 3
- Nenhuma dependencia externa: o programa usa apenas a biblioteca padrao do Python.

## Como executar

Clone o repositorio e entre na pasta do projeto. Em seguida, execute:

```bash
python3 student-grade--manager.py
```

No Windows, se `python3` nao estiver disponivel, use:

```bash
python student-grade--manager.py
```

## Menu

```text
1 - Add student
2 - Add grade
3 - Show students
4 - Ranking
5 - Class statistics
6 - Export to CSV
0 - Save and exit
```

O menu e exibido em ingles no programa. Para adicionar uma nota, informe o nome do estudante e um valor entre 0 e 20. Valores com virgula decimal, como `15,5`, tambem sao aceitos.

## Arquivos gerados

- `students.json`: criado ou atualizado ao escolher `0 - Save and exit`. Cada estudante e armazenado com sua lista de notas.
- `grades.csv`: criado ou substituido ao escolher `6 - Export to CSV`. O arquivo inclui nome, quantidade de notas, media e situacao; estudantes sem notas tambem aparecem na exportacao.

Os arquivos sao gravados no diretorio em que o programa foi iniciado. As estatisticas consideram a media individual de cada estudante que possui notas.

## Estrutura do projeto

```text
student-grade-manager/
├── README.md
└── student-grade--manager.py
```
