from rdkit import Chem
from rdkit.Chem import Descriptors
m=Chem.MolFromSmiles("CC(=O)Oc1ccccc1C(=O)O")
print(round(Descriptors.MolWt(m),1), Chem.MolFromSmiles("C1CC") is None)
