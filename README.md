# Validador de CPF

> 🟢 Júnior — Valida, formata e gera CPFs usando o algoritmo oficial

## Diagrama

```mermaid
flowchart TD
    A[CPF bruto] --> B[Remover não-dígitos]
    B --> C{11 dígitos e não sequencial?}
    C -->|Não| D[❌ Inválido]
    C -->|Sim| E[Calcular 1º dígito verificador]
    E --> F{Bate?}
    F -->|Não| D
    F -->|Sim| G[Calcular 2º dígito verificador]
    G --> H{Bate?}
    H -->|Não| D
    H -->|Sim| I[✅ Válido]
```

## Tecnologias

- Python 3.11+

## Como usar

```bash
python main.py
```

## Estrutura

```
validador-cpf-py/
└── main.py
```
