# 🏭 Maria Benz - Otimização de Produção de Monoblocos

> *Uma aplicação moderna de Pesquisa Operacional com boas práticas de programação Python*

## 📋 Descrição do Problema (Lachtermacher, 2007)

A Maria Benz produz automóveis para o mercado local e para exportação. O primeiro estágio da produção é a fabricação de monoblocos, que posteriormente são enviados para a linha de montagem.

**Objetivo:** Determinar o plano de produção dos próximos 3 meses que **minimize os custos totais** de produção e armazenagem.

### Dados do Problema

| Mês | Custo Produção | Capacidade | Demanda |
|-----|---|---|---|
| 1 | $ 3.000 | 2.500 | 1.000 |
| 2 | $ 3.000 | 2.500 | 2.000 |
| 3 | $ 3.200 | 2.000 | 3.000 |

**Custo de Armazenagem:** $ 200/mês

---

## ✨ Características da Solução

### 🎯 Boas Práticas de Programação

- ✅ **Type Hints** - Tipagem estática para melhor IDE support
- ✅ **Docstrings** - Documentação completa de todas as funções
- ✅ **Separação de Responsabilidades** - Funções bem definidas e reutilizáveis
- ✅ **Configuração Centralizada** - Constantes em um único lugar
- ✅ **Tratamento de Erros** - Validação robusta de dados
- ✅ **Logging Estruturado** - Rastreamento completo da execução

### 🎨 Interface Visual

- **Dashboard colorido** com status de execução
- **Tabelas formatadas** com resumo de produção
- **Validação visual** de demanda vs. produção
- **Ícones e painéis** para melhor legibilidade

### 📦 Tecnologias

- **PuLP** - Modelagem e resolução de programação linear
- **Rich** - Outputs visuais no terminal com cores e tabelas
- **Logging** - Rastreamento estruturado com Rich

---

## 🚀 Como Usar

### 1️⃣ Instalação

```bash
# Clone ou baixe o repositório
cd pesquisa-operacional_intro

# Crie um ambiente virtual (opcional mas recomendado)
python -m venv .venv

# Ative o ambiente virtual
# No Windows:
.\.venv\Scripts\activate
# No macOS/Linux:
source .venv/bin/activate

# Instale as dependências
pip install -r requirements.txt
```

### 2️⃣ Executar a Otimização

```bash
python po.py
```

### 📊 Resultado Esperado

O programa exibirá:

```
🏭 MARIA BENZ - OTIMIZAÇÃO DE PRODUÇÃO 🏭

📊 RESULTADO DA OTIMIZAÇÃO

Plano de Produção (Monoblocos)
┏━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━┓
│ Mês Prod. │ Mês Consum. │ Qtd   │ Custo Unit. │ Custo Total │
├─────────────┼─────────────┼───────┼─────────────┼─────────────┤
│ Mês 1     │ Mês 1     │ 1.000 │ $ 3.000,00  │ $ 3.000.000,00 │
└─────────────┴─────────────┴───────┴─────────────┴─────────────┘

✅ Otimização concluída com sucesso!
Custo Total: $ 18.700.000,00
```

---

## 📁 Estrutura do Projeto

```
pesquisa-operacional_intro/
├── po.py                    # Script principal de otimização
├── requirements.txt         # Dependências do projeto
├── README.md               # Este arquivo
├── Atividade0_1_MQG.ipynb  # Solução em Jupyter Notebook
└── Solution.ipynb          # Notebook adicional
```

---

## 🔧 Customização

Para modificar os parâmetros do problema, edite as constantes no início de `po.py`:

```python
# Dados do problema (Lachtermacher, 2007)
CUSTOS_PRODUCAO: Dict[int, int] = {1: 3000, 2: 3000, 3: 3200}
CUSTOS_ARMAZENAGEM: int = 200
CAPACIDADE_PRODUCAO: Dict[int, int] = {1: 2500, 2: 2500, 3: 2000}
DEMANDA: Dict[int, int] = {1: 1000, 2: 2000, 3: 3000}
```

---

## 📚 Referências

- **Lachtermacher, G.** (2007) - Pesquisa Operacional na Tomada de Decisões
- **PuLP Documentation** - https://coin-or.github.io/pulp/
- **Rich Python Library** - https://rich.readthedocs.io/

---

## 💡 Conceitos de Pesquisa Operacional

Este projeto demonstra:

- **Programação Linear** - Modelo matemático para otimização
- **Problema de Transporte** - Tipo específico de PL
- **Análise de Custo-Benefício** - Trade-off produção vs. armazenagem

---

## 📝 Licença

Projeto educacional - Uso livre para fins acadêmicos

---

## 🙋 Sugestões de Melhoria

- [ ] Adicionar interface gráfica (GUI)
- [ ] Suporte a múltiplos períodos
- [ ] Análise de sensibilidade
- [ ] Exportar resultados em PDF
- [ ] Visualizar gráficos dos custos

---

*Desenvolvido com ❤️ em Python*
