# Exemplo de arquitetura limpa com Flask

Este projeto demonstra uma implementação simples de **CRUD de Livros** utilizando **Flask**, a **Arquitetura Limpa**, respeitando os princípios do **S.O.L.I.D**.

A ideia é mostrar como separar responsabilidades em camadas, manter o código testável, extensível e de fácil manutenção.

## Antes de começar...

A estrutura utilizada no projeto foi pensada para ser didática, porém ser simples e utilizável em projetos reais. Quando estamos aplicando conceitos de arquitetura e código limpo, queremos ir além das organizações de pastas, queremos focar em arquiteturas e padrões de projeto para adicionar interpretação semântica às camadas e classes. 

Como dito, anteriormente, o objetivo é manter o código testável, extensível e de fácil manutenção.

## 🧱 Estrutura do Projeto

```
flask-clean-arch/
├─ app.py                              # Ponto de entrada principal (injeção de dependência e bootstrap do Flask)
├─ adapters/
│  ├─ book_controller.py               # Controller HTTP (Blueprint Flask) para os endpoints de livros
│  └─ serializers.py                   # Conversão de entidades e DTOs em formatos JSON
│
├─ domain/
│  ├─ entities/
│  │  └─ book.py                       # Entidade de domínio Book
│  ├─ repositories/
│  │  ├─ __init__.py
│  │  └─ book_repository.py            # Interface (abstração) do repositório de livros
│  └─ __init__.py
│
├─ infra/
│  ├─ __init__.py
│  ├─ db.py                            # Configuração do SQLAlchemy e conexão com o banco
│  ├─ models/
│  │  ├─ __init__.py
│  │  └─ book_orm.py                   # Modelo ORM que representa o Book no banco de dados
│  └─ sqlalchemy_book_repository.py    # Implementação concreta do BookRepository usando SQLAlchemy
│
├─ usecases/
│  ├─ __init__.py
│  ├─ errors.py                        # Exceções e erros específicos da camada de aplicação
│  ├─ book/
│  │  ├─ __init__.py
│  │  ├─ dtos.py                       # DTOs (inputs/outputs) usados pelos casos de uso
│  │  ├─ usecase.py                    # Interface base genérica (UseCase[Input, Output])
│  │  ├─ create_book_usecase.py        # Caso de uso: criar livro
│  │  ├─ get_book_usecase.py           # Caso de uso: obter livro por ID
│  │  ├─ list_books_usecase.py         # Caso de uso: listar todos os livros
│  │  ├─ update_book_usecase.py        # Caso de uso: atualizar livro
│  │  └─ delete_book_usecase.py        # Caso de uso: deletar livro
│
├─ .env                                # Variáveis de ambiente (config do banco, etc.)
├─ .flake8                             # Configuração do linter flake8
├─ .gitignore
└─ README.md                           # Documentação e instruções do projeto
```

Antes de descrever as camadas e responsabilidades, descreverei algumas decisões técnicas importantes:

## ⚙️ Decisões Técnicas Importantes

### 🧠 `@dataclass`

As entidades e DTOs utilizam o decorator `@dataclass` para:

* Reduzir código boilerplate (sem precisar implementar `__init__`, `__repr__` etc);
* Deixar os objetos **imutáveis** (`frozen=True`);
* Garantir **simplicidade e legibilidade**.

### 💡 Type Hints e `Optional`

O código utiliza **type hints** e o tipo `Optional` para deixar claro o que é obrigatório e o que pode ser nulo.
Exemplo:

```python
published_year: Optional[int]
```

Isso melhora a autocompletação, a leitura e a segurança do código (facilitando o uso de linters e análise estática).

### 🧩 Protocol vs ABC

Optei por usar **`Protocol`** (do módulo `typing`) em vez de `ABC` (`abc.ABC`) para definir as interfaces.

**Por quê?**

* `Protocol` permite **tipagem estrutural** — ou seja, qualquer classe que **tenha os mesmos métodos** é considerada compatível.
* Evita herança rígida e permite **maior flexibilidade e testabilidade**.
* Ideal para aplicar **Dependency Inversion** sem acoplamento forte.

Exemplo:

```python
class BookRepository(Protocol):
    def add(self, book: Book) -> None: ...
```

Qualquer classe que implemente `add`, `get`, `list`, `update`, e `delete` será aceita como `BookRepository`, sem precisar herdar explicitamente dela.


## 🧩 Camadas e Responsabilidades

### **Domain**

Camada mais interna, independente de qualquer framework.
Contém:

* **Entities**: Modelos de negócio, com regras básicas e validações.
* **Repositories (Protocol)**: Contratos (interfaces) para acessar dados.

Essa camada **nunca importa nada de Flask, SQLAlchemy, ou bibliotecas externas** — mantendo a independência e a pureza do domínio.

### **Use Cases**

Camada que define **a lógica de aplicação**.
Cada caso de uso tem uma responsabilidade única (ex: `CreateBook`, `UpdateBook`, etc).

Essa camada depende apenas de abstrações (`BookRepository`) e das entidades.
Aqui é onde aplicamos o **Single Responsibility** e o **Dependency Inversion (D)** do SOLID.

É comum, em alguns projetos, os use cases não serem representados explicitamente, ficando "implícitos" nas camadas de infra ou adapters.

Em alguns casos, por exemplo, no framework `SpringBoot`, cria-se o `BookService` onde cada método é semelhante a um caso de uso.

### **Infra**

Camada que implementa detalhes técnicos, como persistência em banco de dados.
No exemplo, usamos o **SQLAlchemy** como ORM e criamos a classe `SQLAlchemyBookRepository`, que **implementa a interface** `BookRepository`.

Dessa forma, poderíamos facilmente trocar o banco (SQLite → Postgres) sem alterar as regras de negócio.


### **Adapters**

Camada que faz a ponte entre o mundo externo e o domínio — também conhecida como **Ports & Adapters**, ou **Arquitetura Hexagonal**.

* O **adapter de entrada** é o `http_controller.py`, que traduz requisições HTTP em chamadas para os *use cases*.
* O **adapter de saída** é o `sqlalchemy_repository.py`, que traduz as chamadas dos *use cases* para comandos SQL.

Esses adaptadores fazem o papel de **portas (ports)** e **adaptadores (adapters)** no estilo **Hexagonal Architecture**.

👉 **Sim**, este projeto aplica o conceito da arquitetura hexagonal — as bordas (Flask e SQLAlchemy) ficam desacopladas do centro (domínio e casos de uso).

## 🚀 Execução

1. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```
2. Rode o servidor:

   ```bash
   python app.py
   ```

3. Teste os endpoints:

   * `POST /books` → criar livro
   * `GET /books` → listar livros
   * `GET /books/<id>` → obter livro
   * `PUT /books/<id>` → atualizar
   * `DELETE /books/<id>` → remover

## Fluxo dos dados

De forma resumida, temos:

```
[Flask Controller]
     ↓
[UseCase/Application Layer]
     ↓
[Domain Entities + Repository Interface]
     ↓
[Infra Repository Implementation (DB)]
```

A requisição chega no controller (Adapter), que tem como única responsabilidade receber os dados da requisição HTTP, convertê-los para DTOs e acionar o caso de uso correspondente.

O UseCase (Application Layer) contém a regra de negócio específica da aplicação — é ele quem orquestra o fluxo entre as entidades de domínio e os repositórios, garantindo que todas as validações e políticas de negócio sejam aplicadas corretamente.

As entidades de domínio representam o núcleo do sistema, contendo apenas lógica de negócio pura e independente de qualquer tecnologia externa. Elas interagem com o Repository Interface, que define um contrato abstrato para persistência de dados, sem conhecer detalhes da implementação.

Por fim, a infraestrutura (Infra Repository Implementation) fornece a implementação concreta desses repositórios — por exemplo, acessando um banco de dados relacional, NoSQL ou um serviço externo — cumprindo o contrato definido no domínio.

Esse fluxo garante baixo acoplamento, alta testabilidade e uma arquitetura limpa, onde cada camada tem uma única responsabilidade bem definida.

## ✅ Benefícios da Arquitetura Limpa

* **Alta coesão e baixo acoplamento**
* **Testes unitários simples** (usecases independem de Flask/DB)
* **Fácil manutenção e evolução**
* **Camadas substituíveis** (frameworks, banco, APIs)
* **Código claro e orientado ao domínio**

## 📚 Conclusão

Este exemplo mostra como o Flask pode ser usado de forma **profissional e escalável** com princípios da **Clean Architecture** e **S.O.L.I.D**.

A separação entre **adapters**, **usecases**, **domain** e **infra** permite evoluir o sistema sem dor de cabeça, mantendo a regra de ouro:

> “**As regras de negócio não devem depender de frameworks.**” — *Robert C. Martin (Uncle Bob)*

### Dicas e observações

1. Em Flask, Django e outras tecnologias web em Python, é comum encontrar arquivos com múltiplas classes ou funções, especialmente em projetos menores. No entanto, conforme o sistema cresce, organizar cada classe ou responsabilidade em seu próprio arquivo tende a facilitar a manutenção e leitura do código. Por experiência, as views e controllers tendem a crescer rapidamente — ao aplicar corretamente os princípios do S.O.L.I.D, é provável que os arquivos se mantenham mais enxutos, mas não hesite em quebrar o código em módulos menores se isso melhorar a clareza e testabilidade.

2. Utilize os conceitos de Value Object para representar valores que possuem identidade baseada em seus atributos e não em uma chave primária. Isso é útil para encapsular validações e garantir consistência — por exemplo, um Email, CPF, ou Price podem ser Value Objects com suas próprias regras de negócio e validações internas.

3. Centralize validações e regras de negócio na camada de use cases ou entities, e não nas views. A view deve apenas interpretar a requisição e delegar o processamento.

4. Ao lidar com dependências (como repositórios ou serviços externos), prefira a injeção de dependências explícita. Isso permite fácil troca de implementações, especialmente em testes.

5. Evite dependências diretas de frameworks dentro da camada de domínio. Use interfaces e abstrações — o domínio deve ser o mais puro possível, sem importar módulos como flask ou sqlalchemy.

6. Em testes, mantenha mocks e fakes simples para validar o comportamento dos casos de uso. O foco deve ser testar a lógica de negócio, não a infraestrutura.

7. Considere o uso de blueprints (Flask) ou apps (Django) para modularizar domínios dentro da aplicação — por exemplo, separar os módulos books, users, orders, etc., cada um com suas rotas, usecases, entidades e repositórios.

8. Utilize dataclasses ou pydantic para estruturar DTOs e garantir tipagem e validação de entrada e saída de dados. Isso reduz erros e melhora a previsibilidade da aplicação.

9. Sempre que possível, documente o fluxo e as dependências entre camadas, especialmente em projetos que seguem Clean Architecture. Isso ajuda novos desenvolvedores a entender rapidamente a organização e as responsabilidades do código.
