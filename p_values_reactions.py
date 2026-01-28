import pandas as pd
from scipy.stats import ttest_ind

df = pd.read_excel('data/reaction_to_abundance_mapping_ev5.xlsx')

data = df
# print(data)

samle_to_condition = {'S1': 'Cirrhosis', 'S2': 'Control','S3': 'Cirrhosis','S5': 'Control', 'S6': 'Cirrhosis',
                      'S7': 'Control', 'S8': 'Control', 'S9': 'Control', 'S16': 'Control','S17': 'Control',
                      'S18': 'Cirrhosis',  'S19': 'Cirrhosis', 'S20': 'Control', 'S21': 'Control', 'S24': 'Cirrhosis',
                      'S27': 'Cirrhosis','S28': 'Control','S30': 'Control', 'S31': 'Cirrhosis', 'S34': 'Cirrhosis',
                      'S37': 'Cirrhosis','S38': 'Control', 'S39': 'Control',  'S41': 'Control','S43': 'Control'}

all_samples = list(samle_to_condition.keys())
control_cols = [s for s in all_samples if samle_to_condition[s] == "Control"]
cirr_cols = [s for s in all_samples if samle_to_condition[s] == "Cirrhosis"]

p_values = []

# berechnung jede zeile
for _, row in data.iterrows():
    ctrl = row[control_cols].astype(float)
    cirr = row[cirr_cols].astype(float)

    # ttest : vergleich mittelwerte der gruppen, fehlende werte ignorieren

    _, p = ttest_ind(ctrl, cirr, equal_var=False, nan_policy="omit")
    # pwert wird gespeichert
    p_values.append(p)

# ergebnisse dem df hinzugefügen
data["p_value"] = [f"{p:.2e}" for p in p_values]

print(data)

# als excel speichern
data.to_excel("data/reaction_p_values.xlsx", index=False)
