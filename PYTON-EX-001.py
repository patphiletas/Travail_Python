
# name="Luke Skywalker"
# name2="Leia Organa"
# name3="Han Solo"
# name4=input("avec qui ?")

# print(name,"et",name2,"vont voir",name3,"avec",name4)
# # print(len(name4))
# persos=[name, name2, name3, name4]
# # print(len(persos))

# # print(type(persos))
# # print(type(name))
# # print(len(name4))

# x=(len(name))
# y=(len(name2))
# z=(len(name4))

# addition=lambda x,y,z:x + y - z

# temp =addition(x, y, z)
# print(temp)


# Exercice 1 — print() + variables ✅ (déjà fait)
# Déclare nom, age, ville et affiche une phrase de présentation.
nom="Patrick"
age=30
ville="Paris"
print("Je m'appelle", nom, "et j'ai", age, "ans et j'habite à", ville)

# Exercice 2 — input()
# Demande à l'utilisateur son âge et dans combien d'années il veut savoir son âge
# puis affiche : "Dans [nombre d'années], tu auras [âge futur]"

nom2=input("Ton prénom ?")
age2=int(input("Ton âge?"))
date2=int(input("Dans combien d'années ?"))
age3=age2+date2


print(f"Bonjour {nom2}, tu as {age2} ans ! Dans {date2} ans, tu auras {age3} ans !")

# Exercice 3 — Demande un mot à l'utilisateur et affiche combien de lettres il contient.

motMystère=input("Donne moi un mot et je te dirai combien de lettres il contient : ")
print("Le mot mystère contient", len(motMystère),"lettres")

# Exercice 4 — type()
# Crée 4 variables de types différents (string, int, float, list) et affiche le type de chacune avec type().

name4="Pat"
age4=50
taille=1.79
amis=["Sam", "Isa", "Tom", "Eva"]

print(name4, type(name4))
print(age4, type(age4))
print(taille, type(taille))
print(amis, type(amis))

# Exercice 6 — str()
# Demande l'âge de l'utilisateur, puis construis une phrase en utilisant str() pour concaténer avec + (sans f-string cette fois).

age_user=input("Ton âge beau gosse ?")
print("Tu as "+str(age_user)+ " ans !")


# Exercice 7 — range()
# Affiche tous les nombres de 1 à 10 avec une boucle for et range().
for i in range(1,11):
    print(i)


#     Exercice 8 — Tout combiner
# Demande un prénom et un nombre N à l'utilisateur. Affiche le prénom N fois, avec son numéro :
# 1 - Patrick
# 2 - Patrick
# 3 - Patrick

prenom=input("Donne moi ton prénom !")
N=int(input("Donne moi un nombre !"))

for i in range(1,N+1):
    print(i,"–", prenom)


# Nouvelle série — Conditions if / elif / else

# Exercice 1 — Majeur ou mineur
# Demande l'âge de l'utilisateur. Affiche "Tu es majeur" ou "Tu es mineur" selon le cas.

age_user=int(input("Quel âge as-tu ?"))

if age_user<18:
    print("Tu es mineur")
else :
    print("tu es majeur")



# Exercice 2 — Positif, négatif ou zéro
# Demande un nombre. Affiche s'il est positif, négatif ou égal à zéro.

nombre=int(input("Donne moi un nombre entier. Je te dirai s'il est négatif ou positif"))

if nombre<0:
    print(f"{nombre} est négatif")
elif nombre > 0:
    print(f"{nombre} est positif")
else :
    print(f"{nombre} n'est ni positif, ni négatif")



# Exercice 3 — Note scolaire
# Demande une note sur 20. Affiche :

# "Excellent" si ≥ 16
# "Bien" si ≥ 12
# "Passable" si ≥ 10
# "Insuffisant" en dessous

note_user=int(input("Quelle est ta note (un entier de 0 à 20) ?"))

if note_user >= 16 :
    print("Excellent")
elif note_user>=12:
    print("Bien")
elif note_user>=10:
    print("Passable")
else :
    print("Insuffisant")




# Exercice 4 — Mot de passe
# Définis un mot de passe dans le code. Demande à l'utilisateur de le saisir. Affiche "Accès autorisé" ou "Accès refusé".

mot_de_passe="azertyuiop"

password=input("Écrivez votre mot de passe")

if password==mot_de_passe:
    print("Accès autorisé")
else:
    print("Accès refusé")



# Exercice 5 — FizzBuzz
# Affiche les nombres de 1 à 20. Si le nombre est divisible par 3 affiche "Fizz", par 5 affiche "Buzz", par les deux affiche "FizzBuzz", sinon le nombre.


for i in range (1, 21):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)


#         On continue avec les listes — tu en as déjà utilisé une dans l'exercice 4.

# Exercice 1 — Créer et afficher
# Crée une liste de 5 fruits. Affiche la liste entière, puis affiche uniquement le premier et le dernier élément.


liste_fruits=["orange", "fraise", "abricot", "pomme", "banane"]
print(liste_fruits)
print(liste_fruits[0], liste_fruits[-1])


# Exercice 2 — Modifier une liste
# Reprends la liste de fruits. Ajoute un fruit avec .append(), supprime-en un avec .remove(), puis affiche la liste mise à jour.

liste_fruits=["orange", "fraise", "abricot", "pomme", "banane"]
liste_fruits.append("framboise")
liste_fruits.remove("orange")
print(liste_fruits)


# Exercice 3 — Parcourir une liste
# Crée une liste de 5 prénoms. Affiche chaque prénom avec une boucle for, précédé de son numéro (commence à 1).

prenoms=["Sara", "Eva", "Sam", "Bob","Mika"]
for i in range(len(prenoms)):
    print(i+1, prenoms[i], len(prenoms[i]))


# Exercice 4 — Longueur et recherche
# Crée une liste de nombres. Affiche combien d'éléments elle contient avec len(), et vérifie si un nombre donné par l'utilisateur est dans la liste avec in.

liste_nombres=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(len(liste_nombres))

nombre_user=int(input("Donnez un nombre entier"))

if nombre_user in liste_nombres:
    print(f"{nombre_user} est dans la liste")
else:
    print(f"{nombre_user} n'est pas dans la liste")

# Exercice 5 — Mini agenda
# Crée une liste vide. Demande à l'utilisateur d'entrer 3 tâches une par une (avec input()), ajoute-les à la liste, puis affiche toutes les tâches numérotées.


mini_agenda=[]

if len(mini_agenda)<2:
    for i in range(0,2):
        mini_agenda.append
    else:
        print(mini_agenda)


mini_agenda=[]

for i in range(3):
        tache_entree=input("entre une tâche")
        mini_agenda.append(tache_entree)
        
for i in range(len(mini_agenda)):
    print(i+1, mini_agenda[i])