# Exemplo de arquitetura limpa com Flask

Este projeto demonstra uma implementação simples de **CRUD de Livros** utilizando **Flask**, a **Arquitetura Limpa**, respeitando os princípios do **S.O.L.I.D**.

A ideia é mostrar como separar responsabilidades em camadas, manter o código testável, extensível e de fácil manutenção.

## Antes de começar...

A estrutura utilizada no projeto foi pensada para ser didática, porém ser simples e utilizável em projetos reais. Quando estamos aplicando conceitos de arquitetura e código limpo, queremos ir além das organizações de pastas, queremos focar em arquiteturas e padrões de projeto para adicionar interpretação semântica às camadas e classes. 

Como dito, anteriormente, o objetivo é manter o código testável, extensível e de fácil manutenção.

## 🧱 Estrutura do Projeto

```
book_crud_clean/
├─ app.py                      # Bootstrap e injeção de dependência
├─ domain/
│  ├─ entities.py              # Entidade de domínio (Book)
│  └─ repositories.py          # Interface do repositório (gateway)
├─ usecases/
│  ├─ dtos.py                  # DTOs de entrada/saída
│  ├─ errors.py                # Exceções de domínio
│  └─ book_usecases.py         # Casos de uso (regras de negócio)
├─ infra/
│  ├─ db.py                    # Configuração do SQLAlchemy
│  └─ sqlalchemy_repository.py  # Implementação concreta do repositório
└─ adapters/
   ├─ http_controller.py       # Controladores Flask (interface HTTP)
   └─ serializers.py           # Serialização dos objetos de domínio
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
