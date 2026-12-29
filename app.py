import pandas as pd;
import matplotlib.pyplot as plt;
import streamlit as st;

st.title("Dashboard Analisis Transisi Energi ASEAN")
st.write("Perbandingan Energi Fossil dan Energi Bersih dari Tahun 2000-2024")

df=pd.read_csv('Dataset/energy_data_clean.csv')

list_country=sorted(df['country'].unique())
select_country=st.sidebar.selectbox("Pilih Negara:",list_country)

country_data=df[df['country']==select_country]

col1,col2,col3 = st.columns(3)
col1.metric("Total Fossil",f"{country_data['fossil_energy'].iloc[-1]:,.0f} TWh")
col2.metric("Total Clean",f"{country_data['clean_energy'].iloc[-1]:,.0f} TWh")
col1.metric("Presentase Energi Bersih",f"{country_data['clean_presentase'].iloc[-1]:,.1f} TWh")

st.subheader(f"Perjalanan Energi di{select_country}")

fig, ax = plt.subplots(figsize=(10,5))
ax.plot(country_data['year'],country_data['fossil_energy'],label='Fossil (Kotor)',color='red')
ax.plot(country_data['year'],country_data['clean_energy'],label='Clean (Bersih)',color='green')
ax.set_xlabel('Tahun')
ax.set_ylabel('TWh')
ax.legend()
ax.grid(True, alpha=0.3)
st.pyplot(fig)

df_2024=country_data[country_data['year']==2024]
sumber=['biofuel_electricity','oil_electricity','gas_electricity','coal_electricity','hydro_electricity','solar_electricity','wind_electricity']
nilai=[]
for nama in sumber:
    nilai.append(df_2024[nama].iloc[0])



lab=sumber=['biofuel','oil','gas','coal','hydro','solar','wind']
st.subheader(f"Bauran Listrik {select_country}-2024")
fig2, ax2=plt.subplots(figsize=(8,5))
ax2.pie(nilai,autopct="%1.1f%%",startangle=90)
ax2.legend(lab,loc="center left",bbox_to_anchor=(1,0.5))
st.pyplot(fig2)

fossil_awal=country_data['fossil_energy'].iloc[0]
fossil_akhir=country_data['fossil_energy'].iloc[-1]
clean_awal=country_data['clean_energy'].iloc[0]
clean_akhir=country_data['clean_energy'].iloc[-1]


naik_fossil=((fossil_akhir-fossil_awal)/fossil_awal)*100
naik_bersih=((clean_akhir-clean_awal)/clean_awal)*100
st.info(f"Dari Tahun 2000 sampai 2024, energy fossil di {select_country} naik {naik_fossil:.0f}%, sedangkan energi bersih naik {naik_bersih:.0f}%. Artinya energi kotor naik lebih cepat, jadi transisi energi masih tertinggal.")

st.subheader("Lihat Datanya")
st.dataframe(country_data[['year','fossil_energy','clean_energy','clean_presentase']])