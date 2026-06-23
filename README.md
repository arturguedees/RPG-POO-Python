# 🎮 Ruína Fantasmagórica

RPG de texto desenvolvido em Python com foco na aplicação de Programação Orientada a Objetos, arquitetura modular, testes automatizados e boas práticas de desenvolvimento.

O projeto simula uma aventura interativa em uma ruína misteriosa, onde o jogador escolhe uma classe, enfrenta inimigos, evolui seu personagem e toma decisões que impactam o desenrolar da história.

---

## 🚀 Principais Funcionalidades

* Sistema de classes jogáveis (Mago, Arqueiro e Cavaleiro)
* Combate baseado em turnos
* Sistema de progressão e evolução de personagem
* Rolagem de dados para ataques e eventos
* Narrativa interativa com múltiplas escolhas
* Sistema de pontuação persistente
* Tratamento de erros e validação de entradas
* Testes automatizados com `unittest`

---

## 🏗️ Arquitetura do Projeto

O projeto foi estruturado seguindo o princípio de separação de responsabilidades, tornando o código mais organizado, reutilizável e de fácil manutenção.

```text
src/
└── ruina_fantasmagorica/
    ├── main.py
    ├── personagens.py
    ├── combate.py
    ├── historia.py
    ├── dados.py
    ├── regras.py
    ├── persistencia.py
    └── interface.py
```

### Responsabilidade dos módulos

| Módulo          | Responsabilidade                     |
| --------------- | ------------------------------------ |
| personagens.py  | Classes e herança dos personagens    |
| combate.py      | Mecânica de batalhas                 |
| historia.py     | Fluxo narrativo do jogo              |
| dados.py        | Sistema de rolagem de dados          |
| regras.py       | Regras de negócio                    |
| persistencia.py | Armazenamento de pontuações          |
| interface.py    | Componentes de interação com usuário |
| main.py         | Ponto de entrada da aplicação        |

---

## 💻 Tecnologias Utilizadas

* Python 3
* Programação Orientada a Objetos (POO)
* Herança
* Polimorfismo
* Modularização
* unittest
* Git
* GitHub

---

## 🧠 Conceitos Aplicados

Durante o desenvolvimento foram utilizados conceitos importantes de engenharia de software:

* Encapsulamento de regras de negócio
* Herança entre classes de personagens
* Reutilização de código
* Separação de responsabilidades
* Testes automatizados
* Tratamento de exceções
* Persistência simples em arquivos
* Organização em módulos independentes

---

## 🧪 Testes Automatizados

O projeto possui uma suíte de testes desenvolvida com `unittest`.

Os testes validam:

* Criação de personagens
* Sistema de dano
* Sistema de cura
* Progressão de nível
* Regras de combate
* Sistema de dados
* Tratamento de exceções

### Executar os testes

```bash
python -m unittest discover tests
```

Resultado esperado:

```text
................................
----------------------------------------------------------------------
Ran 32 tests

OK
```

---

## ▶️ Como Executar

Clone o repositório:

```bash
git clone <url-do-repositorio>
```

Acesse a pasta:

```bash
cd ruina-fantasmagorica
```

Execute o jogo:

```bash
python run.py
```

---

## 📈 Aprendizados

Este projeto permitiu praticar:

* Desenvolvimento orientado a objetos
* Estruturação de projetos Python
* Escrita de testes automatizados
* Organização de código em camadas
* Versionamento com Git
* Boas práticas de manutenção e legibilidade

---

## 🔮 Melhorias Futuras

* Sistema de inventário
* Mais classes jogáveis
* Novos inimigos e chefes
* Salvamento de progresso
* Banco de dados para rankings
* Interface gráfica com Tkinter ou Pygame
* Cobertura de testes ampliada

---

## 👨‍💻 Autor

**Artur Rollemberg**

Graduando em Sistemas de Informação.

### Competências demonstradas neste projeto

Python • Programação Orientada a Objetos • Testes Unitários • Git • GitHub • Arquitetura Modular • Tratamento de Exceções • Engenharia de Software
