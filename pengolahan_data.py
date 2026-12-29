#Mengimport Library Yang Digunakan
import numpy as np;
import pandas as pd;
import matplotlib as plt;
import seaborn as sns;



#Data Kolom dan Negara Yang Akan Digunakan Dalam Analisis
columns = ['country','year','population','gdp','biofuel_electricity','oil_electricity','gas_electricity','coal_electricity','hydro_electricity','solar_electricity','wind_electricity']
asean_country=['Indonesia','Malaysia','China','Laos','Kamboja','Filiphina','Singapore','Vietnam']


#Membaca Dataset Berupa File
def read_data(path):
    df=pd.read_csv(path)
    return df


#Memfilter Negara Negara
def filtering_country(df,country,first_year,end_year):
    df=df[df['country'].isin(country)]
    df=df[(df['year']>=first_year)&(df['year']<=end_year)]
    return df

#Memfilter Kolom Yang Digunakan
def filtering_column(df,col):
    cols=[x for x in col if x in df.columns]
    return df[cols]

#Data Cleaning (Null,Wrong Values)
def cleaning_data(df,value):
    df=df.fillna(value)
    return df

#Menambah Kolom Energi
def add_energyColumn(df):
    df['fossil_energy']=df['coal_electricity']+df['oil_electricity']+df['gas_electricity']
    df['clean_energy']=df['biofuel_electricity']+df['hydro_electricity']+df['solar_electricity']+df['wind_electricity']
    df['total_energy']=df['fossil_energy']+df['clean_energy']
    df['clean_presentase']=df['clean_energy']/df['total_energy']*100
    return df

#Data PreProccessing
df=read_data('Dataset/owid-energy-data.csv')
df=filtering_country(df,asean_country,2000,2024)
df=filtering_column(df,columns)
df=cleaning_data(df,0)
df=add_energyColumn(df)

#Menyimpan File Yang Sudah Dibersihkan
#df.to_csv('Dataset/energy_data_clean.csv', index=False)

#Pengecekan Nilai Null
print (df.head(10))
print(df.info())

#Visualisasi Data --