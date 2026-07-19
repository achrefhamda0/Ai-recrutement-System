# AI Recruitment System

from models.candidate import Candidate
import json 

candidates = []


def add_candidate():

    print("\n=== Ajouter un candidat ===")

    name = input("Nom du candidat : ")
    cin = input("Cin : ")
    age = int(input("Age : "))
    email = input("Email : ")
    skills = input("Compétences : ")
    experience = int(input("Années d'expérience : "))

    candidate = Candidate(
        cin,
        name,
        age,
        email,
        skills,
        experience
    )

    candidates.append(candidate)
    save_candidates()

    print("✅ Candidat ajouté avec succès")

def show_candidates():

    print("\n=== Liste des candidats ===")

    if not candidates:
        print("Aucun candidat trouvé.")

    else:
        for candidate in candidates:
            candidate.display_info()

def save_candidates():
    data = []
    for candidate in candidates:
        data.append({
            "cin": candidate.cin,
            "name": candidate.name,
            "age": candidate.age,
            "email": candidate.email,
            "skills": candidate.skills,
            "experience": candidate.experience
        })

        with open("data/candidates.json", "w") as file:
            # dump (enregistre les données dans le fichier JSON)
            json.dump (data , file , indent=4)

def load_candidates():
    try:
        with open("data/candidates.json", "r") as file:
            data = json.load(file)
            for item in data:
                candidate = Candidate(
                    item["cin"],
                    item["name"],
                    item["age"],
                    item["email"],
                    item["skills"],
                    item["experience"]
                )
                candidates.append(candidate)
    except FileNotFoundError:
        print ("Aucun fichier de données trouvé. Le programme va créer un nouveau fichier.")

def search_candidates():
    print( "\n==== Recherche de candidats ====")
    cin = input ("Entrez le cin du candidat à rechercher : ")
    found = False
    for candidate in candidates : 
        if candidate.cin == cin: 
            candidate.display_info()
            found = True
            break
    if not found :
        print("Aucun candidat trouvé avec ce cin.")

def analyze_candidates():
    print ("\n=== Analyse des candidats ===")
    cin = input ("Entrez le cin du candidat à analyser : ")
    candidate_found = None

    # Recherche du candidat par cin
    for candidate in candidates :
        if candidate.cin == cin:
            candidate_found = candidate
            break
    # Si aucun candidat n'est trouvé
    if candidate_found is None :
        print ("Aucun candidat trouvé avec ce cin.")
        return
    
    print ("\n Candidat trouvé :")
    candidate_found.display_info()

    # Competences demandées pour l'entreprise
    required_skills = input ("Entrez les compétences demandées pour l'entreprise (séparées par des virgules) : ")
    # Convertir la chaîne de compétences en liste
    required_skills = [skill.strip() for skill in required_skills.split(",")]
    candidate_skills = [skill.strip() for skill in candidate_found.skills.split(",")]
   
    score = 0
    for skill in required_skills:
        if skill in candidate_skills:
            score += 1

    percentage = (score / len(required_skills)) * 100

    print("\n=== Résultat IA ===")

    print("Candidat :", candidate_found.name)

    print("Score de compatibilité :", round(percentage, 2), "%")    


    if percentage >= 70:

        print("✅ Recommandation : Profil excellent")


    elif percentage >= 40:

        print("⚠️ Recommandation : Profil intéressant")


    else:
        print("❌ Recommandation : Profil faible")



load_candidates()
while True:
        
    print("==============================")
    print("     AI Recruitment System")
    print("==============================")

    print("1. Ajouter un candidat")
    print("2. Afficher les candidats")
    print("3. Rechercher un candidat")
    print("4. Analyser un candidat avec l'IA")
    print("5. Quitter")

    choix = input("Votre choix : ")


    if choix == "1":
        add_candidate()

    elif choix == "2":
        show_candidates()

    elif choix == "3":
        search_candidates()
    
    elif choix == "4":
        analyze_candidates()

    elif choix == "5":
        print("Au revoir")
        exit()
    else:
        print("Option incorrecte")