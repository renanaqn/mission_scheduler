import streamlit as st
import heapq
import sqlite3
import pandas as pd
import time
from datetime import datetime

# Configuração da Página
st.set_page_config(
    page_title="CubeSat Mission Control",
    page_icon="🛰️",
    layout="wide"
)

# === BACKEND ===

# Configuração do Banco de Dados SQLite
def init_db():
    """Inicializa o banco de dados e cria a tabela se não existir"""
    conn = sqlite3.connect('logs.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS mission_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_name TEXT,
            priority INTEGER,
            executed_at TEXT
        )
    ''')
    conn.commit()
    conn.close()

def log_mission(description, priority):
    """Insere um log de missão no banco SQL"""
    conn = sqlite3.connect('logs.db')
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO mission_log (task_name, priority, executed_at) VALUES (?, ?, ?)",
        (description, priority, datetime.now().isoformat())
    )
    conn.commit()
    conn.close()

def get_history_df():
    """Lê o banco SQL e retorna um DataFrame do Pandas (Requisito da Vaga)"""
    conn = sqlite3.connect('logs.db')
    df = pd.read_sql_query("SELECT * FROM mission_log ORDER BY id DESC", conn)
    conn.close()
    return df

# O Streamlit roda o script todo a cada clique. Precisamos salvar a Fila na memória.
if 'task_queue' not in st.session_state:
    st.session_state.task_queue = []
    init_db()

def add_task(priority, description):
    """Adiciona na Heap (O(log N))"""
    # Usamos uma tupla (prioridade, descrição)
    # O heapq usa o primeiro elemento da tupla para ordenar
    heapq.heappush(st.session_state.task_queue, (priority, description))

def execute_next():
    """Remove da Heap (O(log N)) e Loga"""
    if st.session_state.task_queue:
        priority, description = heapq.heappop(st.session_state.task_queue)
        log_mission(description, priority)
        return priority, description
    return None, None

# === FRONTEND ===

# Cabeçalho
st.title("🛰️ CubeSat Mission Control")
st.markdown("**Sistema de Escalonamento de Tarefas em Tempo Real (Priority Heap)**")
st.divider()

# Layout em Colunas
col_input, col_queue, col_history = st.columns([1, 1.5, 2])

# Coluna 1: Adição de Tarefas
with col_input:
    st.header("Nova Tarefa")
    with st.form("event_form"):
        desc_input = st.text_input("Descrição da Tarefa", placeholder="Ex: Corrigir Órbita")
        
        # Slider invertido visualmente: 0 é Urgente (Vermelho), 10 é Tranquila (Verde)
        prio_input = st.slider("Nível de Prioridade (0 = Crítico)", 0, 10, 5)
        
        submitted = st.form_submit_button("Agendar Tarefa")
        
        if submitted and desc_input:
            add_task(prio_input, desc_input)
            st.success(f"Tarefa '{desc_input}' agendada!")

# Coluna 2: Fila de Prioridade (visualização da HEAP)
with col_queue:
    st.header("Fila de Execução")
    
    # Botão de Executar
    if st.button("🚀 EXECUTAR PRÓXIMA TAREFA", type="primary", use_container_width=True):
        prio, desc = execute_next()
        if desc:
            if prio == 0:
                st.error(f"⚠️ EXECUTADO CRÍTICO: {desc}")
            else:
                st.success(f"✅ Executado: {desc}")
            time.sleep(0.5) # Efeito visual
            st.rerun() # Atualiza a tela
        else:
            st.info("Sistema Ocioso. Nenhuma tarefa pendente.")

    st.subheader("Aguardando Processamento:")
    
    if st.session_state.task_queue:
        # Para mostrar bonito, ordenamos uma cópia da lista (só por segurança)
        sorted_view = sorted(st.session_state.task_queue)
        
        for p, d in sorted_view:
            # Formatação baseada na urgência
            if p == 0:
                st.error(f"🚨 [PRIO {p}] {d}")
            elif p < 3:
                st.warning(f"⚠️ [PRIO {p}] {d}")
            else:
                st.info(f"📋 [PRIO {p}] {d}")
    else:
        st.write("--- Fila Vazia ---")

# Coluna 3: Histórico dos Eventos (SQL + Pandas)
with col_history:
    st.header("Log de Eventos")
    df = get_history_df()
    
    if not df.empty:
        # Mostra o dataframe interativo
        st.dataframe(
            df, 
            column_config={
                "executed_at": "Hora da Execução",
                "priority": "Prioridade",
                "task_name": "Eventos"
            },
            hide_index=True,
            use_container_width=True
        )
    
        st.caption(f"Total de tarefas executadas: {len(df)}")
    else:
        st.text("Nenhum histórico disponível.")