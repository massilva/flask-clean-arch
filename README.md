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

## 🧩 Camadas e Responsabilidades

### **Domain**

Camada mais interna, independente de qualquer framework.
Contém:

* **Entities**: Modelos de negócio, com regras básicas e validações.

Essa camada **nunca importa nada de Flask, SQLAlchemy, ou bibliotecas externas** — mantendo a independência e a pureza do domínio.
