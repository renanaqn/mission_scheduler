# 🛰️ CubeSat Mission Control
> **Sistema de escalonamento de tarefas críticas para CubeSats utilizando Filas de Prioridade (Heap Binary) e SQL.**
---

## Sobre o Projeto

Em sistemas embarcados aeroespaciais (como CubeSats), recursos de CPU e bateria são escassos. Uma tarefa crítica (como "Correção de Rota") não pode esperar na fila atrás de uma tarefa rotineira (como "Tirar Foto").

Esse projeto é um sistema que simula o "cérebro" de decisão de um satélite. Ele utiliza uma estrutura de dados **Min-Heap** para garantir que a tarefa de maior prioridade seja **sempre** executada primeiro, independentemente da ordem de chegada, com máxima eficiência computacional.

### Objetivo
Demonstrar a aplicação prática de **Estruturas de Dados** em um cenário de missão crítica.

---

## Funcionalidades

* **Escalonamento Inteligente:** Utiliza algoritmo de *Priority Queue* para reordenar tarefas em tempo real;
* **Gestão de Crise:** Tarefas de prioridade 0 (Críticas) furam a fila instantaneamente;
* **Interface de Operação:** Dashboard interativo construído com **Streamlit**;
* **Auditoria de Missão (Black Box):** Registro persistente de todas as tarefas executadas em banco de dados **SQL (SQLite)**;
* **Análise:** Visualização tabular do histórico de execuções com **Pandas**;

---

## Por que Heap e não Lista?

Uma das decisões técnicas mais importantes deste projeto foi a escolha da estrutura de dados.

| Estrutura | Inserção de Tarefa | Buscar Próxima (Crítica) | Descrição |
| :--- | :--- | :--- | :--- |
| **Lista Comum (Array)** | $O(1)$ | $O(N)$ | Lento. O satélite teria que ler a lista toda para achar a emergência. |
| **Lista Ordenada** | $O(N \log N)$ | $O(1)$ | Lento na inserção. Reordenar tudo a cada nova tarefa gasta muita bateria. |
| **Heap Binária (Min-Heap)** | **$O(\log N)$** | **$O(1)$** | **A Escolha Ideal.** Inserção rápida e acesso imediato à prioridade máxima. |

> *A implementação garante que o sistema seja escalável, mantendo performance mesmo com milhares de tarefas na fila.*

Dessa maneira temos aqui a representação de fluxo da Min-Heap de quando é adicionada uma tarefa de alta prioridade:

<div align="center">
  <img src="assets/heap2.png" width="450px" />
</div>

E a representação em Árvore ficaria assim:

<div align="center">
  <img src="assets/heap1.png" width="450px" />
</div>

---

## Demonstração
- Agendamento de Tarefas - O operador insere tarefas com diferentes níveis de prioridade (0 a 10);
- Execução Prioritária - O sistema ignora a ordem de chegada e executa sempre a mais crítica;
- Log SQL - Tabela gerada via Pandas consultando o SQLite;

![img1](assets/streamlit_demo.png)
---