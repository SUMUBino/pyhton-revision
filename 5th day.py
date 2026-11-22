#Revision Day 5 : Nov,22,2026

# Exercises about lists and conditions
 
eleves = ["Alice", "Bruno", "Chloé", "David", "Emma", "Farid"]
notes = [15, 8, 12, 19, 5, 10]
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
print('----------------------------')

