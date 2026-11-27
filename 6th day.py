# Revision DAY6 : 27/11/2026

# Lesson 1 : Tuples

"""
A tuple is a collection of different data types which is ordered and unchangeable (immutable).Tuples are written 
with round brackets, (). Once a tuple is created, we cannot change its values. We cannot use add, insert, remove
methods in a tuple because it is not modifiable (mutable). Unlike list, tuple has few methods. Methods related 
to tuples:

- tuple(): to create an empty tuple
- count(): to count the number of a specified item in a tuple
- index(): to find the index of a specified item in a tuple
- + operator: to join two or more tuples and to create a new tuple
"""

# syntax
empty_tuple = ()
# or using the tuple constructor
empty_tuple = tuple()

#len(), indexing and slicing
fruits = ('banana', 'orange', 'mango', 'lemon')
print(len(fruits))  # 4
print(fruits[3])    # lemon
print(fruits[1:3])  # ('orange','mango')
print(fruits[1:2])  # ('orange',)

### Changing Tuples to Lists
# We can change tuples to lists and lists to tuples. Tuple is immutable if we want to modify a tuple we should change it to a list.

fruits = list(fruits)
print(fruits)     # ['banana', 'orange', 'mango', 'lemon']
fruits[0] = 'apple'
print(fruits)     # ['apple', 'orange', 'mango', 'lemon']
fruits = tuple(fruits)
print(fruits)     # ('apple', 'orange', 'mango', 'lemon')

### Checking an Item in a Tuple
print('orange' in fruits) # True


### Joining Tuples
# We can join two or more tuples using + operator

fruits = ('banana', 'orange', 'mango', 'lemon')
vegetables = ('Tomato', 'Potato', 'Cabbage','Onion', 'Carrot')
fruits_and_vegetables = fruits + vegetables
print(fruits_and_vegetables)

### Deleting Tuples
# It is not possible to remove a single item in a tuple but it is possible to delete the tuple itself using _del_.

del(vegetables)
# print(vegetables)  -> vegetables is not defined

print("---------------------------------")


# Exercises 1
print("Exercice 1 :")
a = (2, 3)
b = (7, 9)
"""
1. Affiche la coordonnée x et y de a en utilisant le unpacking.
2. Calcule la distance entre a et b : √((x2-x1)² + (y2-y1)²) (indice : ** 0.5 pour la racine).
3. Crée un tuple c qui est le milieu de a et b.
"""
x1, y1 = a
x2, y2 = b
print (f"1) \nx1 : {x1} \ny1 : {y1} \nx2 : {x2} \ny2 : {y2}")
# or 
#print ("x1 :",x1, "\ny1 :",y1, "\nx2 :",x2, "\ny2 :", y2)

dist = (((x2-x1)**2)+((y2-y1)**2))**0.5
print("2) la distance entre les points a et b est :",dist)

x3 = (sum([x1,x2]))//2
y3 = (sum([y1,y2]))//2 
c = x3,y3
print(f"le milieu est : {c}") 

#Exercice 2 : Liste de tuples (gestion d'étudiants) 
print("---------------------------- \nExercice 2 :")
etudiants = [
    ("Alice", 20, 15.5),
    ("Bruno", 22, 8.0),
    ("Chloé", 19, 12.5),
    ("David", 21, 18.0),
    ("Emma", 20, 5.5),
]

"""
Chaque tuple = (nom, âge, moyenne).
1. Parcours la liste avec unpacking (for nom, age, moyenne in etudiants) et affiche : Alice (20 ans) : 15.5.
2. Crée une liste admis contenant les noms de ceux qui ont une moyenne ≥ 10.
3. Calcule la moyenne générale de tous les étudiants.
4. Trouve l'étudiant le plus âgé (affiche son nom).
5. Ajoute un nouvel étudiant ("Farid", 23, 14.0) à la liste.
6. Crée une nouvelle liste de tuples (nom, mention) où la mention vaut "TB" si ≥ 16, "B" si ≥ 12, "P" si ≥ 10, sinon "Ajourné".
"""

print("1) et 2) Parcours de la liste et création de la liste des admis :")
admis = []
ajourné = []
for nom, age, moyenne in etudiants:
    print(f"{nom} ({age} ans) : {moyenne}")  
    if moyenne >= 10:
        admis.append(nom)
print("Liste des admis :", admis)

moy= 0
effectif = 0
for nom, age, moyenne in etudiants:
    moy += moyenne
    effectif +=1
moyenne_general = moy/effectif
print("3) la moyenne générale est :",moyenne_general)

plus_age = etudiants[0] # by default we place this variable on the start index
for tupl_etudiants in etudiants:
    if tupl_etudiants[1] > plus_age[1]:
        plus_age = tupl_etudiants
print("4) Le plus âgé :", plus_age[0])

etudiants.append(("Farid", 23, 14.0))
print("5) nouveau etudiant farid dans la liste :",etudiants)

nouvelle_liste =[]
for nom, age, moyenne in etudiants :
    mention = ""
    if moyenne >=16 :
        mention = "TB"
    elif moyenne >=12 :
        mention = "B"
    elif moyenne >=10:
        mention = "P"
    else:
        mention= "Ajourné"
    nouvelle_liste.append((nom,mention))
print(nouvelle_liste)