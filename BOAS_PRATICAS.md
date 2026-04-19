"""
BOAS PRÁTICAS APLICADAS NO PROJETO
====================================

Este documento descreve as boas práticas de programação Python 
implementadas no projeto Maria Benz.

"""

# 1. DOCSTRINGS E TYPE HINTS
# ==========================
# ✅ RUIM:
def criar_problema():
    problema = LpProblem("Prod", LpMinimize)
    return problema

# ✅ BOM:
from typing import Tuple, Dict

def criar_problema_otimizacao() -> Tuple[LpProblem, Dict]:
    """
    Cria o modelo de programação linear para otimização de produção.
    
    Returns:
        Tuple contendo:
            - LpProblem: Problema de otimização configurado
            - Dict: Dicionário com as variáveis de decisão
    
    Raises:
        ValueError: Se os dados de entrada forem inválidos
    """
    # Código aqui...
    pass


# 2. CONSTANTES E CONFIGURAÇÃO CENTRALIZADA
# ===========================================
# ✅ RUIM:
def funcao1():
    custo = 3000
    # ...

def funcao2():
    custo = 3000  # Duplicado! 💔
    # ...

# ✅ BOM:
CUSTOS_PRODUCAO: Dict[int, int] = {1: 3000, 2: 3000, 3: 3200}

def funcao1():
    custo = CUSTOS_PRODUCAO[1]
    # ...

def funcao2():
    custo = CUSTOS_PRODUCAO[1]  # Reutilizado ❤️
    # ...


# 3. TRATAMENTO DE ERROS
# =======================
# ✅ RUIM:
def processar_dados(dados):
    resultado = dados['valor'] / dados['divisor']  # Pode explodir!
    return resultado

# ✅ BOM:
def processar_dados(dados: Dict) -> float:
    """Processa dados com validação."""
    try:
        if not all(v > 0 for v in dados.values()):
            raise ValueError("Todos os valores devem ser positivos")
        
        resultado = dados['valor'] / dados['divisor']
        return resultado
        
    except KeyError as e:
        logger.error(f"Chave ausente: {e}")
        raise ValueError(f"Dados inválidos: {e}") from e
    except ZeroDivisionError:
        logger.error("Tentativa de divisão por zero")
        raise ValueError("Divisor não pode ser zero")


# 4. SEPARAÇÃO DE RESPONSABILIDADES
# ==================================
# ✅ RUIM - Função faz tudo:
def fazer_tudo():
    problema = LpProblem('X', LpMinimize)
    x = LpVariable('x', lowBound=0)
    problema += x
    problema.solve()
    print(f"Resultado: {value(problema.objective)}")

# ✅ BOM - Cada função tem um propósito:
def criar_problema_otimizacao() -> Tuple[LpProblem, Dict]:
    """Cria o problema"""
    pass

def configurar_funcao_objetivo(problema: LpProblem, variaveis: Dict) -> None:
    """Configura objetivo"""
    pass

def resolver_problema(problema: LpProblem) -> bool:
    """Resolve"""
    pass

def exibir_resultados(problema: LpProblem, variaveis: Dict) -> None:
    """Exibe resultados"""
    pass


# 5. NOMENCLATURA E CONVENÇÕES
# =============================
# ✅ RUIM - Nomes confusos:
x = 1  # O que é x?
y = 2  # O que é y?
z = x + y  # Sem contexto!

# ✅ BOM - Nomes descritivos:
capacidade_producao_mes1 = 2500  # Claro!
demanda_mes1 = 1000  # Óbvio!
producao_total = capacidade_producao_mes1 + demanda_mes1  # Compreensível!

# Para variáveis de loop rápido:
for i in range(10):  # OK para loops simples
    print(i)


# 6. LOGGING ESTRUTURADO
# ======================
# ✅ RUIM - Print desorganizado:
print("iniciando")
print("dados:", dados)
print("resultado:", resultado)

# ✅ BOM - Logging estruturado:
import logging
logger = logging.getLogger(__name__)

logger.info("Iniciando processo...")
logger.debug(f"Dados recebidos: {dados}")
logger.info(f"✓ Resultado calculado: {resultado}")

# Se houver erro:
logger.error(f"Erro ao processar: {erro}")
logger.warning("Este valor está fora dos limites esperados")


# 7. MAIN GUARD
# =============
# ✅ RUIM - Código solto:
from pulp import *
problema = LpProblem('X', LpMinimize)
# ... mais código aqui

# ✅ BOM - Usando main guard:
def main() -> None:
    """Função principal"""
    try:
        logger.info("Iniciando...")
        # ... código aqui
        logger.info("Concluído com sucesso!")
    except Exception as e:
        logger.error(f"Erro: {e}")

if __name__ == "__main__":
    main()


# 8. TYPE HINTS AVANÇADOS
# =======================
from typing import Optional, List, Union

# ✅ BOM - Tipos claros:
def processar_demanda(
    demanda: Dict[int, int],
    limite: Optional[int] = None,
    retornar_lista: bool = False
) -> Union[Dict, List]:
    """
    Processa demanda com tipo flexível de retorno.
    
    Args:
        demanda: Dicionário de demanda por mês
        limite: Limite máximo (opcional)
        retornar_lista: Se True, retorna lista; senão, retorna dict
        
    Returns:
        Resultado processado em formato Dict ou List
    """
    if retornar_lista:
        return list(demanda.values())
    return demanda


# 9. COMPREHENSIONS E EXPRESSÕES FUNCIONAIS
# ==========================================
# ✅ RUIM - Loop tradicional verboso:
variaveis_selecionadas = []
for variavel in variaveis:
    if variavel.varValue > 0:
        variaveis_selecionadas.append(variavel)

# ✅ BOM - List comprehension conciso:
variaveis_selecionadas = [
    v for v in variaveis if v.varValue and v.varValue > 0
]

# ✅ BOM - Dict comprehension:
custos_por_mes = {
    mes: CUSTOS_PRODUCAO[mes] 
    for mes in range(1, 4)
}


# 10. CONTEXT MANAGERS E RECURSOS
# ================================
# ✅ RUIM - Risco de vazamento de recursos:
arquivo = open('dados.txt', 'r')
dados = arquivo.read()
arquivo.close()  # E se houver erro antes?

# ✅ BOM - Context manager:
with open('dados.txt', 'r') as arquivo:
    dados = arquivo.read()
    # Arquivo fechado automaticamente, mesmo em erro!


# RESUMO DAS BOAS PRÁTICAS APLICADAS
# ====================================
"""
✅ Type Hints (PEP 484)
   - Melhora IDE autocomplete
   - Facilitada detecção de erros
   - Documentação automática

✅ Docstrings (PEP 257)
   - Documentação clara das funções
   - Acessível via help()
   - Geração automática de docs

✅ Nomes Descritivos
   - Código auto-documentável
   - Menos necessidade de comentários
   - Manutenção mais fácil

✅ Separação de Responsabilidades
   - Funções com um propósito único
   - Fácil de testar
   - Reutilizável

✅ Tratamento de Erros
   - Código mais robusto
   - Experiência melhor do usuário
   - Debugging facilitado

✅ Constantes Centralizadas
   - Manutenção simplificada
   - Uma fonte de verdade
   - Fácil configuração

✅ Logging Estruturado
   - Rastreamento de execução
   - Suporte a diferentes níveis
   - Integração com ferramentas

✅ Main Guard
   - Código reutilizável como módulo
   - Testes facilitados
   - Melhor organização

✅ Documentação de Projeto
   - README claro
   - requirements.txt bem organizado
   - Exemplos de uso

✅ Versionamento
   - Compatibilidade conhecida
   - Reprodutibilidade
   - Rastreamento de mudanças
"""
