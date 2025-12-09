import streamlit as st
import Chatbot as bot

st.set_page_config(page_title="O Bot", page_icon="🤔", layout="centered")


# Configuração inicial da página
st.title("🤔 O Bot")
st.caption("Implementação do projeto integrador entre tecnologias de I.A Generativa e Síntese de voz da Microsot")


# Inicialização da memória (cache)
if "messages" not in st.session_state:
    st.session_state.messages = [
        {'role': 'system', 'content': "Você é um professor assistente prestativo e conciso"}
    ]
    
# RENDERIZAR AS MENSAGENS ANTIGAS
for msg in st.session_state.messages:
    if msg['role'] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg['content'])
            
#  ÁREA DE INTERAÇÃO
prompt = st.chat_input("Pergunte para O Bot...")

if prompt:
    # 1. Exibir e guardar a mensagem do usuário
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({'role': 'user', 'content': prompt})
    
    # 2. Gerar a resposta do chatgpt
    with st.chat_message("assistant"):
        with st.spinner("Estou pesquisando, logo logo te apresento a resposta..."):
            
            #Processamento da função de resposta da i.a
            resposta_chatbot = bot.obter_resposta_ia(st.session_state.messages)
            
            st.markdown(resposta_chatbot)

            # Sinteze de fala
            # Variável = lugar destinado ao armazenamento da variável(o que a variável vai armazenar)
            respondendo = bot.falar_texto(resposta_chatbot) 
            # ou bot.falar_texto(resposta_chatbot)

    st.session_state.messages.append({'role': 'assistant', "content": resposta_chatbot})

with st.sidebar:
    # Botao para reconhecer a fala do microfone
    if st.button("🎙️ Falar pelo Microfone 🎤"):

        aviso = st.info("Estou ouvindo, fala que eu te escuto...")

        texto_ouvido, resposta_ia = bot.conversar_por_voz(st.session_state.messages)

        aviso.empty()

        # Validaçao de reconhecimento de fala
        if texto_ouvido:
            st.success(f"O texto foi reconhecido com sucesso!")

            # Adicionar a mensagem do usuário ai chat
            st.session_state.messages.append({'role': 'user', 'content': texto_ouvido})
            
            #exibir a msg no chat
            with st.chat_message("user"):
                st.markdown(texto_ouvido)
            
            with st.chat_message("assistant"):
                st.markdown(resposta_ia)

            st.session_state.messages.append({'role': "assistant", "content": resposta_ia})

            st.rerun() #atualiza o site
        
        else:
            st.warning("Não foi possível reconhecer nenhuma fala, tente novamente")

    if st.button("🚮 Limpar Conversa 🗑️"):
        st.session_state.messages = [
            {'role': 'system', 'content': 'Você é um professor assistente prestativo e conciso'}
        ]
        st.rerun()
