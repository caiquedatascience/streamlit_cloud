import streamlit as st

# Configuração da página (deve ser a primeira linha)
st.set_page_config(page_title="Gestão de Medidores", layout="wide")

st.title("📊 Relatório de Substituição de Medidores")
st.markdown("Preencha os campos abaixo para gerar o comparativo visual.")

# --- ENTRADA DE DADOS ---
with st.container(border=True):
    col_a, col_b = st.columns(2)
    
    with col_a:
        st.subheader("⬅️ Equipamentos Antigos")
        m_antigo = st.text_input('ID Medidor Antigo')
        l_antigo = st.number_input('Leitura Medidor Antigo', value=0.0)
        ptz_nc_a = st.text_input('ID PTZ NC Antigo')
        l_ptz_nc_a = st.number_input('Leitura PTZ NC Antigo', value=0.0)
        ptz_cor_a = st.text_input('ID PTZ Corrigido Antigo')
        l_ptz_cor_a = st.number_input('Leitura PTZ Corrigido Antigo', value=0.0)

    with col_b:
        st.subheader("➡️ Equipamentos Novos")
        m_novo = st.text_input('ID Medidor Novo')
        l_novo = st.number_input('Leitura Medidor Novo', value=0.0)
        ptz_nc_n = st.text_input('ID PTZ NC Novo')
        l_ptz_nc_n = st.number_input('Leitura PTZ NC Novo', value=0.0)
        ptz_cor_n = st.text_input('ID PTZ Corrigido Novo')
        l_ptz_cor_n = st.number_input('Leitura PTZ Corrigido Novo', value=0.0)

    btn_gerar = st.button("Gerar Relatório Visual", type="primary", use_container_width=True)

# --- SAÍDA VISUAL (RELATÓRIO) ---
if btn_gerar:
    st.divider()
    
    # 1. Título do Relatório
    st.header("📋 Resultado do Processamento")
    
    # 2. Uso de Métricas (Visual de Dashboard)
    st.subheader("Leituras Principais")
    m1, m2, m3 = st.columns(3)
    
    # Comparamos o novo com o antigo visualmente
    m1.metric(label=f"Medidor: {m_novo}", value=l_novo, delta=f"Antigo: {l_antigo}")
    m2.metric(label=f"PTZ NC: {ptz_nc_n}", value=l_ptz_nc_n, delta=f"Antigo: {l_ptz_nc_a}")
    m3.metric(label=f"PTZ Corrigido: {ptz_cor_n}", value=l_ptz_cor_n, delta=f"Antigo: {l_ptz_cor_a}")

    # 3. Comparativo Lado a Lado em Cards
    st.markdown("---")
    c1, c2 = st.columns(2)

    with c1:
        with st.expander("🔍 Detalhes da Retirada (Antigo)", expanded=True):
            st.info(f"**Medidor:** {m_antigo} \n\n **Leitura:** {l_antigo}")
            st.info(f"**PTZ NC:** {ptz_nc_a} \n\n **Leitura:** {l_ptz_nc_a}")
            st.info(f"**PTZ Corrigido:** {ptz_cor_a} \n\n **Leitura:** {l_ptz_cor_a}")

    with c2:
        with st.expander("✅ Detalhes da Instalação (Novo)", expanded=True):
            st.success(f"**Medidor:** {m_novo} \n\n **Leitura:** {l_novo}")
            st.success(f"**PTZ NC:** {ptz_nc_n} \n\n **Leitura:** {l_ptz_nc_n}")
            st.success(f"**PTZ Corrigido:** {ptz_cor_n} \n\n **Leitura:** {l_ptz_cor_n}")

    # 4. Botão para copiar/imprimir (Dica extra)
    st.button("🖨️ Imprimir Relatório", on_click=lambda: st.toast("Função de impressão em desenvolvimento!"))