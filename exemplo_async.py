import time
import asyncio


async def calcular_imposto(faturamento):
    print("Total em impostos: ", faturamento*0.1)


async def calcular_bonus_funcionarios(vendas):
    for funcionario in vendas:
        venda = vendas[funcionario]
        print(funcionario, "Bonus: ", venda * 0.05)
        await asyncio.sleep(1)  # apenas esta função será impactada pelo sleep.
        # await para esperar essa tarefa acabar enquanto executa outras


async def fechamento():
    vendas = {
        "Joao": 1500,
        "Marcos": 500,
        "Josefa": 5000,
        "Marcelo": 10000
    }
    faturamento = 1000
    tarefa1 = asyncio.create_task(calcular_bonus_funcionarios(vendas))
    tarefa2 = asyncio.create_task(calcular_imposto(faturamento))
    print("Finalizado")
    await tarefa1
    await tarefa2
    # Como essas tarefas tem retorno, usa-se o metodo await para que seja executado antes do print ''finalizado'', caso contrário, o código primeiro irá retornar ''Finalizado'' e depois o resultado das funções


asyncio.run(fechamento())
