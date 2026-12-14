import pandas as pd
import plotly.express as px
import streamlit as st

car_data = pd.read_csv('vehicles.csv')  # lendo os dados


st.header('Tabela original')
st.dataframe(car_data)


# opcao = 'botao'  # opção de criar gráficos: 'botao' ou 'checkbox
opcao = 'checkbox'  # opção de criar gráficos: 'botao' ou 'checkbox

if opcao == 'botao':

    # opção 1: usar botões para criar os gráficos
    # criar botão do histograma
    hist_button = st.button('Criar histograma')

    if hist_button:  # se o botão for clicado
        # escrever uma mensagem
        st.write(
            'Criando um histograma para o conjunto de dados de anúncios de vendas de carros')

        # criar um histograma
        fig = px.histogram(car_data, x="odometer")

        # exibir um gráfico Plotly interativo
        st.plotly_chart(fig, width="stretch")

    # criar botão do gráfico de dispersão
    scatter_button = st.button('Criar gráfico de dispersão')

    if scatter_button:  # se o botão for clicado
        st.write('Criando um gráfico de dispersão: quilometragem x preço')
        fig = px.scatter(car_data, x="odometer", y="price")
        st.plotly_chart(fig, width="stretch")

# se não é opção de botão, então é opção de caixa de seleção
else:
    # Opção 2: usar caixas de seleção para criar os gráficos
    # caixas de seleção
    build_histogram = st.checkbox('Criar um histograma')
    build_scatter = st.checkbox('Criar um gráfico de dispersão')

    if build_histogram:  # se a caixa do histograma estiver marcada
        st.write('Criando um histograma para a coluna odometer')
        fig_hist = px.histogram(car_data, x="odometer")
        st.plotly_chart(fig_hist, width="stretch")

    if build_scatter:  # se a caixa da dispersão estiver marcada
        st.write('Criando um gráfico de dispersão: quilometragem x preço')
        fig_scatter = px.scatter(car_data, x="odometer", y="price")
        st.plotly_chart(fig_scatter, width="stretch")


# Agora com a alteração do config.toml, se abre neste link localmente:
# http://localhost:10000
