#Revision Day 5 : Nov,22,2026

# Exercises about lists and conditions
print(' EXercices 1 ----------------------------')
eleves = ["Alice", "Bruno", "Chloé", "David", "Emma", "Farid"]
notes = [18, 8, 12, 19, 5, 10]
"""
Part 1 : lists
1) Affiche le nombre d'élèves dans la classe.
2) Affiche le nom et la note du premier et du dernier élève.
3) Ajoute un nouvel élève, "Gabrielle", avec la note 14.
4) Calcule et affiche la moyenne de la classe (utilise sum() et len()).
5) Affiche la meilleure et la pire note (utilise max() et min()).
"""

print("1)",notes)
print(f"2) le premier eleve est : {eleves[0]} et sa note est {notes[0]} \n le dernier eleve est : {eleves[-1]} et sa note est {notes[-1]}")
eleves.append("Gabriel")
notes.append(14)
print("3)",eleves)
print(notes)
sum(notes)
print("4) la moyenne",len(notes))
print(f"5) la meilleure note est {max(notes)} tandis que la pire est {min(notes)}")
print(' EXercices 2 ----------------------------')

# Part 2 : conditions 
"""
Parcours la liste avec une boucle for et affiche pour chaque élève une appréciation selon sa note :
note ≥ 16 : "Excellent"
note ≥ 12 : "Bien"
note ≥ 10 : "Passable"
sinon : "Insuffisant"
Exemple de sortie : Alice a 15 : Bien
Crée une liste admis contenant les noms des élèves qui ont 10 ou plus, et une liste refuses pour les autres. Affiche-les.
"""
admis = []
refuses = []
for i in range(len(notes)) :
    if notes[i]>=16 :
      print(f"{eleves[i]} a {notes[i]}: Excellent")
      admis.append(eleves[i])
    elif notes[i]>= 12 :
      print(f"{eleves[i]} a {notes[i]}: Bien")
      admis.append(eleves[i])       
    elif notes[i]>= 10 :
      print(f"{eleves[i]} a {notes[i]}: Passable")
      admis.append(eleves[i])
    else :
      print(f"{eleves[i]} a {notes[i]}: insuffisant")
      refuses.append(eleves[i])
print ("les eleves admis sont : ", admis)
print ("les eleves refuses sont : ", refuses)
print(" another way with zip() function ####################")

#another way to resolve the algorithm is :
for eleve, note in zip(eleves, notes):
    if note >= 16:
        print(f"{eleve} a {note} : Excellent")
        admis.append(eleve)
    elif note >= 12:
        print(f"{eleve} a {note} : Bien")
        admis.append(eleve)
    elif note >= 10:
      print(f"{eleve} a {note} : Bien")
      admis.append(eleve)
    else:
      print(f"{eleve} a {note} : insuffisant")
      refuses.append(eleve)
print ("les eleves admis sont : ", admis)
print ("les eleves refuses sont : ", refuses)


print(' EXercices 3 ----------------------------')

"""
Partie 3 : Bonus
Vérifie si "Emma" est dans la liste des élèves. Si oui, affiche sa note, sinon affiche "Élève introuvable".
Affiche le nom de l'élève qui a la meilleure note (indice : utilise .index()).
Si la moyenne de la classe est supérieure ou égale à 12, affiche "Bon niveau général", sinon "La classe doit progresser".
"""
if "Emma" in eleves:
 a = eleves.index("Emma")
 print(f"Emma est au {a}ieme indice du tableau est a pour note : {notes[a]}")
 
else:
 print("Eleve introuvable")
