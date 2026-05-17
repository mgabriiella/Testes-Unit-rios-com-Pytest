# 🧮 Calculadora — Testes Unitários com Pytest

Projeto desenvolvido como atividade avaliativa (VA2) da disciplina de Qualidade de Software, com foco na escrita de testes unitários utilizando o framework **Pytest**.

---

## 📁 Estrutura do Projeto

```
projeto_pytest/
├── src/
│   └── calculadora.py       # Funções matemáticas implementadas
├── tests/
│   └── test_calculadora.py  # Testes unitários
└── doc/
    └── exemplo.execucao.txt # Exemplo de execução
```

---

## ⚙️ Funcionalidades Testadas

| Função | Descrição |
|---|---|
| `somar(a, b)` | Soma dois números |
| `subtrair(a, b)` | Subtrai b de a |
| `multiplicar(a, b)` | Multiplica dois números |
| `dividir(a, b)` | Divide a por b (lança erro se b = 0) |

---

## 🧪 Testes Implementados

### `subtrair()`
- Subtração de dois números positivos
- Subtração com resultado negativo
- Subtração envolvendo zero

### `multiplicar()`
- Multiplicação de dois números positivos
- Multiplicação por zero
- Multiplicação de números negativos

> Todos os testes seguem o padrão **AAA (Arrange-Act-Assert)** e possuem docstrings descritivas.

---

## ▶️ Como Executar

**1. Instale o pytest:**
```bash
pip install pytest
```

**2. Execute os testes:**
```bash
pytest tests/test_calculadora.py -v
```

**Resultado esperado:**
```
10 passed in 0.02s
```

---

## 🛠️ Tecnologias

- Python 3.x
- Pytest