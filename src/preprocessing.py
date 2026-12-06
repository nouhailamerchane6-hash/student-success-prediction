import pandas as pd 
def load_data(path):
         """Charger les donnees depuis un fichier CSV.""" 
      return pd.read_csv(path) 

def explore_data(data):
         """Afficher un apercu et des statistiques descriptives.""" 
      print(data.head())
       print(data.info()) 
      print(data.describe())

def check_missing_values(data):
    """Compter les valeurs manquantes par colonne.""" 
   return data.isnull().sum() 


def clean_data(data): 
   """Supprimer les lignes contenant des valeurs manquantes.""" 
    return data.dropna() 

import pandas as pd


def clean_data(data):
    """
    Nettoyer les données en supprimant les lignes vides.
    """
    data = data.dropna()

    return data

def remove_duplicates(data):
    data = data.drop_duplicates()
    return data