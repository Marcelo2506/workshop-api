# workshop-api

## 🧪 Exercício 01.0 — Simulação de servidor gerando dados

Neste exercício, é simulado o comportamento de um servidor que está constantemente gerando dados. O código cria números aleatórios de forma contínua e os armazena em um arquivo (`numeros.txt`), representando um sistema que produz dados ao longo do tempo.

Essa abordagem ajuda a entender como sistemas reais funcionam no backend, onde informações são geradas, registradas e ficam disponíveis para consumo posterior.

---

## 🧪 Exercício 01.1 — Simulação de API consumindo dados

Neste exercício, é feita a simulação de uma API consumindo dados de uma fonte, que neste caso é o arquivo `numeros.txt` (representando um banco de dados).

O código lê o último valor gerado, realiza um processamento (dobrar o número) e exibe o resultado. Isso representa o funcionamento de uma API que recebe uma requisição, busca dados em um banco e retorna uma resposta processada.

A combinação dos dois exercícios demonstra, de forma prática, a separação entre:
- Quem gera os dados (servidor)
- Quem consome e processa os dados (API)

---

## 🧪 Exercício 03 — Criação de API com FastAPI

Neste exercício, é apresentado um exemplo prático de criação de uma API utilizando o framework FastAPI.

O código define uma aplicação simples com dois endpoints:

- `/` → retorna uma mensagem padrão ("Hello World"), representando um endpoint básico de teste  
- `/outra_funcionalidade` → simula um segundo recurso da API  

O objetivo é demonstrar, na prática, como estruturar uma API real, definindo rotas (endpoints) e retornando respostas no formato JSON.

Esse exercício marca a transição da simulação para a implementação real de uma API, permitindo entender como expor dados e funcionalidades através de requisições HTTP.

---

## 🧪 Exercício 04 — Testando a API na prática

Neste exercício, é realizada uma requisição HTTP para a API criada anteriormente, utilizando a biblioteca `requests`.

O código faz uma chamada para o endpoint `/outra_funcionalidade` e imprime a resposta em formato JSON no terminal.

O objetivo é validar, na prática, que a API está em funcionamento, simulando o comportamento de um cliente consumindo um serviço real. Essa etapa representa a “prova real” de que a API está ativa, acessível e respondendo corretamente às requisições.

---

## 🧪 Exemplo Async — Assincronismo em APIs

Este exemplo demonstra o uso de programação assíncrona com `asyncio`, permitindo que múltiplas tarefas sejam executadas de forma concorrente sem bloquear o fluxo principal da aplicação.

No código, duas tarefas são criadas:
- Cálculo de impostos  
- Cálculo de bônus de funcionários  

Ambas são executadas “ao mesmo tempo” utilizando `asyncio.create_task()`, enquanto o programa continua seu fluxo. Isso simula um cenário muito comum em APIs, onde múltiplas operações (como consultas a banco, chamadas externas ou processamentos) precisam ocorrer sem travar a aplicação.

### ⚡ Importância para APIs

Em aplicações reais, especialmente com FastAPI:

- Requisições podem envolver operações lentas (I/O), como:
  - consultas em banco de dados  
  - chamadas para outras APIs  
  - leitura de arquivos  

Sem assincronismo:
- cada requisição fica bloqueada até terminar  
- o sistema atende menos usuários simultaneamente  

Com assincronismo:
- a API consegue atender várias requisições ao mesmo tempo  
- melhora desempenho e escalabilidade  
- uso mais eficiente de recursos  

### 🔄 Diferença entre Sync, Async e Paralelismo

**Sync (Síncrono)**  
- Executa uma tarefa por vez  
- Bloqueante  
- Só inicia a próxima quando a anterior termina  

**Async (Assíncrono)**  
- Permite alternar entre tarefas enquanto uma está aguardando (I/O)  
- Não bloqueante  
- Ideal para operações de rede, banco e arquivos  

**Paralelismo**  
- Execução real simultânea (em múltiplos núcleos)  
- Indicado para tarefas pesadas de CPU  

### 🎯 Resumo

- Sync → simples, porém bloqueante  
- Async → ideal para APIs e I/O  
- Paralelismo → ideal para processamento pesado  

### 💡 Conexão com o projeto

Esse conceito é essencial para entender como APIs modernas conseguem:
- atender múltiplos usuários simultaneamente  
- evitar travamentos durante operações lentas  
- escalar melhor em produção  