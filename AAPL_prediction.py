import yfinance as yf
import matplotlib.pyplot as plt
import pandas as pd

apple = yf.Ticker("AAPL")
print("Starting program")
historique_prix = apple.history(period="60d")
prix_cloture=historique_prix['Close']
nombre_jours = 7
nombre_tests = 50

erreurs_simple = []
erreurs_lineaire = []
erreurs_agressive = []

prev_simple = []
prev_lineaire = []
prev_agressive = []
dates_previsions = []

for jour in range(nombre_tests):
  position = -(jour+1)
  date_jour=prix_cloture.index[position]
  prix_reel = prix_cloture.iloc[position]
  derniers_prix = prix_cloture.iloc[position-nombre_jours:position]
  poids_lineaires = list(range(1,nombre_jours+1))
  poids_aggressifs = [2**i for i in range(nombre_jours)]
  prevision_simple= derniers_prix.mean()
  prevision_lineaire = sum(poids_lineaires*derniers_prix)/sum(poids_lineaires)
  prevision_agressive = sum(poids_aggressifs*derniers_prix)/sum(poids_aggressifs)
  err_simple = abs(prevision_simple - prix_reel)
  err_lineaire = abs(prevision_lineaire-prix_reel)
  err_agressive = abs(prevision_agressive-prix_reel)
  erreurs_simple.append(err_simple)
  erreurs_lineaire.append(err_lineaire)
  erreurs_agressive.append(err_agressive)
  prev_simple.append(prevision_simple)
  prev_lineaire.append(prevision_lineaire)
  prev_agressive.append(prevision_agressive)
  dates_previsions.append(date_jour)


moy_err_simple = sum(erreurs_simple)/len(erreurs_simple)
moy_err_lineaire = sum(erreurs_lineaire)/len(erreurs_lineaire)
moy_err_agressive = sum(erreurs_agressive)/len(erreurs_agressive)

plt.plot(prix_cloture.index,prix_cloture.values,color = "blue",linewidth= 2,label = "Prix historique",zorder=1)
plt.plot(dates_previsions,prev_simple,color="green",linewidth=1,label="Prev Simple",zorder = 2)
plt.plot(dates_previsions,prev_lineaire,color="orange",linewidth=1,label = "Prev Lineaire",zorder=2)
plt.plot(dates_previsions,prev_agressive,color="red",linewidth=1,label = "Prev Agressive",zorder=2)
plt.show()

print("="*50)
print("RESULTATS SUR", nombre_tests,"JOURS")
print("="*50)
print("Erreur moyenne SIMPLE :", round(moy_err_simple,2),"$")
print("Erreur moyenne LINEAIRE :", round(moy_err_lineaire,2),"$")
print("Erreur moyenne AGRESSIVE :", round(moy_err_agressive,2),"$")
print("="*50)