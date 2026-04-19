"""
Otimização de Produção de Monoblocos - Maria Benz
====================================================

Aplicação de Pesquisa Operacional para minimização de custos de produção
e armazenamento usando Programação Linear.

Autor: Projeto de Otimização josiel Barros
Data: 2026
Versão: 2.0 - Melhorias de código e visualização
"""

from typing import Dict, Tuple
from pulp import LpProblem, LpVariable, LpMinimize, value, LpStatus
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.logging import RichHandler
import logging

# ========================
# CONFIGURAÇÃO E CONSTANTES
# ========================

# Inicializar console Rich para outputs visuais
console = Console()

# Configurar logging com cores
logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[RichHandler(console=console)]
)
logger = logging.getLogger("OtimizacaoProducao")

# Dados do problema (Lachtermacher, 2007)
CUSTOS_PRODUCAO: Dict[int, int] = {1: 3000, 2: 3000, 3: 3200}
CUSTOS_ARMAZENAGEM: int = 200
CAPACIDADE_PRODUCAO: Dict[int, int] = {1: 2500, 2: 2500, 3: 2000}
DEMANDA: Dict[int, int] = {1: 1000, 2: 2000, 3: 3000}


# ========================
# FUNÇÕES PRINCIPAIS
# ========================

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
    logger.info("Criando modelo de otimização...")
    
    # Validar dados
    if not all(v > 0 for v in CAPACIDADE_PRODUCAO.values()):
        raise ValueError("Capacidade de produção deve ser positiva")
    
    # Definir tipo de problema
    problema = LpProblem("Producao_Monoblocos_MariaB", LpMinimize)
    
    # Criar variáveis de decisão
    # xij = quantidade produzida no mês i para consumo no mês j
    variaveis = {}
    for i in range(1, 4):
        for j in range(i, 4):  # j >= i (não produz retroativamente)
            var_name = f"x{i}{j}"
            variaveis[var_name] = LpVariable(var_name, lowBound=0, cat='Continuous')
    
    logger.info(f"✓ {len(variaveis)} variáveis de decisão criadas")
    
    return problema, variaveis


def configurar_funcao_objetivo(problema: LpProblem, variaveis: Dict) -> None:
    """
    Define a função objetivo: minimizar custos de produção e armazenagem.
    
    Args:
        problema: Problema de otimização
        variaveis: Dicionário com as variáveis de decisão
    """
    logger.info("Configurando função objetivo...")
    
    custo_total = 0
    
    # Custo de produção + custo de armazenagem
    for (var_name, var) in variaveis.items():
        mes_producao = int(var_name[1])
        mes_consumo = int(var_name[2])
        
        # Custo = produção + (armazenagem × meses armazenado)
        custo_unitario = CUSTOS_PRODUCAO.get(mes_producao, 0)
        meses_armazenados = mes_consumo - mes_producao
        custo_armazenagem = CUSTOS_ARMAZENAGEM * meses_armazenados
        
        custo_total += (custo_unitario + custo_armazenagem) * var
    
    problema += custo_total, "Custo_Total"
    logger.info("✓ Função objetivo configurada: Minimizar (Produção + Armazenagem)")


def adicionar_restricoes(problema: LpProblem, variaveis: Dict) -> None:
    """
    Adiciona as restrições do problema de produção.
    
    Args:
        problema: Problema de otimização
        variaveis: Dicionário com as variáveis de decisão
    """
    logger.info("Adicionando restrições...")
    
    # Restrições de capacidade de produção
    for mes in range(1, 4):
        vars_mes = [v for k, v in variaveis.items() if k[1] == str(mes)]
        if vars_mes:
            problema += (
                sum(vars_mes) <= CAPACIDADE_PRODUCAO[mes],
                f"Capacidade_Mes_{mes}"
            )
    
    # Restrições de demanda (atender exatamente a demanda de cada mês)
    for mes in range(1, 4):
        vars_consumo = [v for k, v in variaveis.items() if k[2] == str(mes)]
        if vars_consumo:
            problema += (
                sum(vars_consumo) == DEMANDA[mes],
                f"Demanda_Mes_{mes}"
            )
    
    logger.info("✓ Todas as restrições adicionadas com sucesso")


def resolver_problema(problema: LpProblem) -> bool:
    """
    Resolve o modelo de otimização.
    
    Args:
        problema: Problema de otimização configurado
        
    Returns:
        bool: True se resolvido com sucesso, False caso contrário
    """
    logger.info("Resolvendo problema de otimização...")
    problema.solve()
    
    status = LpStatus[problema.status]
    if status == "Optimal":
        logger.info(f"✓ Solução ótima encontrada!")
        return True
    else:
        logger.error(f"✗ Status: {status}")
        return False


def exibir_resultados(problema: LpProblem, variaveis: Dict) -> None:
    """
    Exibe os resultados da otimização de forma visual e formatada.
    
    Args:
        problema: Problema resolvido
        variaveis: Dicionário com as variáveis de decisão
    """
    console.print()  # Espaço
    
    # Título
    title = Text("📊 RESULTADO DA OTIMIZAÇÃO", style="bold cyan")
    console.print(Panel(title, border_style="cyan"))
    
    # Tabela de produção
    tabela_producao = Table(title="Plano de Produção (Monoblocos)", show_header=True, header_style="bold magenta")
    tabela_producao.add_column("Produção (Mês)", style="cyan")
    tabela_producao.add_column("Consumo (Mês)", style="cyan")
    tabela_producao.add_column("Quantidade", style="yellow", justify="right")
    tabela_producao.add_column("Custo Unitário", style="green", justify="right")
    tabela_producao.add_column("Custo Total", style="red", justify="right")
    
    custo_detalhado_total = 0
    
    for var_name in sorted(variaveis.keys()):
        var = variaveis[var_name]
        if var.varValue and var.varValue > 0:
            mes_prod = int(var_name[1])
            mes_cons = int(var_name[2])
            qtd = var.varValue
            meses_arm = mes_cons - mes_prod
            custo_unit = CUSTOS_PRODUCAO[mes_prod] + CUSTOS_ARMAZENAGEM * meses_arm
            custo_linha = qtd * custo_unit
            custo_detalhado_total += custo_linha
            
            tabela_producao.add_row(
                f"Mês {mes_prod}",
                f"Mês {mes_cons}",
                f"{qtd:.0f}",
                f"$ {custo_unit:,.2f}",
                f"$ {custo_linha:,.2f}"
            )
    
    console.print(tabela_producao)
    console.print()
    
    # Resumo de custos
    custo_total = value(problema.objective)
    tabela_resumo = Table(title="Resumo Financeiro", show_header=False, box=None)
    tabela_resumo.add_row(Text("Custo Total de Otimização:", style="bold"), Text(f"$ {custo_total:,.2f}", style="bold green"))
    console.print(tabela_resumo)
    console.print()
    
    # Demanda vs Produção
    logger.info("Validação de Demanda:")
    for mes in range(1, 4):
        vars_consumo = [v for k, v in variaveis.items() if k[2] == str(mes)]
        total_produzido = sum(v.varValue for v in vars_consumo if v.varValue)
        logger.info(f"  Mês {mes}: Demanda = {DEMANDA[mes]} | Produzido = {total_produzido:.0f} ✓")


def main() -> None:
    """Função principal - executa toda a otimização."""
    try:
        # Banner inicial
        console.print()
        banner = Text("🏭 MARIA BENZ - OTIMIZAÇÃO DE PRODUÇÃO 🏭", style="bold cyan")
        console.print(Panel(banner, border_style="cyan", expand=False))
        console.print()
        
        logger.info("Iniciando processo de otimização...")
        logger.info(f"Demanda: {DEMANDA}")
        logger.info(f"Capacidade: {CAPACIDADE_PRODUCAO}")
        logger.info(f"Custo de armazenagem: $ {CUSTOS_ARMAZENAGEM}/mês\n")
        
        # Criar e resolver
        problema, variaveis = criar_problema_otimizacao()
        configurar_funcao_objetivo(problema, variaveis)
        adicionar_restricoes(problema, variaveis)
        
        console.print()  # Espaço
        
        if resolver_problema(problema):
            exibir_resultados(problema, variaveis)
            console.print(Panel(
                "✅ Otimização concluída com sucesso!",
                border_style="green",
                style="bold green"
            ))
        else:
            console.print(Panel(
                "❌ Não foi possível encontrar solução ótima",
                border_style="red",
                style="bold red"
            ))
        
        console.print()  # Espaço final
        
    except Exception as e:
        logger.error(f"Erro durante otimização: {str(e)}")
        console.print(Panel(
            f"❌ ERRO: {str(e)}",
            border_style="red",
            style="bold red"
        ))


# ========================
# PONTO DE ENTRADA
# ========================

if __name__ == "__main__":
    main()