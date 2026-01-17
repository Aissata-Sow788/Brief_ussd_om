import json
import os
deduc_montant = 0
code_secret = "1200"
from datetime import datetime

file_name = "solde.json"
historique = "historique_transfert.json"
#========================================MENU PRINCIPAL========================================
def menu():
    print("----------------Bienvenue sur Orange Money----------------")
    print("1: Consulter le solde")
    print("2: Acheter un forfait")
    print("3: Effectuer un transfert")
    print("4: Annuler transfert")
    print("5: Historique transaction")
    print("0: Quitter")
    print("------------------------------------------------------------")


#======================================SOLDE PERSISTANT=====================================================
def charger_solde():
    try:
         with open(file_name, "r") as fichier:
              data = json.load(fichier)
              return data["solde"]
    except FileNotFoundError:
        return 100000
 
def sauvegarder_solde(solde):
     with open(file_name, "w") as fichier:
          json.dump({"solde" : solde}, fichier, indent=4)   

solde_om = charger_solde()           
          

#==========================================TRANSFERT ET ANNULER TRANSFERT========================================


def Effectuer_transfert():
        global solde_om
        transfert_montant = 0
        choix = ""

        print("Vous allez saisir votre numero.")
        numero = input("Entrez votre numero: ").strip()
        if len(numero)!= 9 or not numero.isdigit():
            print("numero invalide")
            menu()
            return 
            
        transfert_montant = (input("Entrez un montant:"))
        if not transfert_montant.isdigit():
            print("Transaction non autoriser")
            print("9: Acceuill")
            print("0: Quitter")
            choix = input("entrez votre choix :")
        
            if choix == "9":
                  menu()
            elif choix == "0":
                  exit()
            return
            
        transfert_montant = int(transfert_montant)

        if transfert_montant <= 0:
           print("Montant invalide")
           return 


        if transfert_montant > solde_om:
            print("solde inssufissant")
            return
        
        code = input("Entrez votre code secret pour valider : ")
        if code != code_secret:
            print("Code invalide.")
        else:
            solde_om -= transfert_montant
            sauvegarder_solde(solde_om)
            print(f"le numero destinataire {numero}")
            print(f"MOntant tranferer {transfert_montant}")
            print(f"Nouveau Solde :{charger_solde()}")
            print("")
        
            ajout_transfert(numero, transfert_montant)
           

           
#====================================ANNULER TRANSFERT======================================================
def annulation_transfert():
    history = charger_historique()

    if not history:
        print("Aucun transfert à annuler.")
        return

    print("9: Accueil")
    print("0: Annuler le dernier transfert")
    choix = input("Votre choix : ")

    if choix == "9":
        return

    elif choix == "0":
        dernier = history[-1]  
        
        if dernier["statut"] == True:
            print("Transfert déjà annulé.")
            return

        confirmer = input("Pour annuler la transaction, entrez votre code secret : ")

        if confirmer != code_secret:
            print("Code incorrect. Annulation refusée.")
            return

        solde = charger_solde()
        solde += dernier["montant"]
        sauvegarder_solde(solde)

        dernier["statut"] = True
        sauvegarder_historique(history)

        print("Transfert annulé avec succès")
        print(f"Numéro : {dernier['numero']}")
        print(f"Montant annulé : {dernier['montant']}")
        print(f"Nouveau solde : {solde}")
        menu()

#==============================================HISTORIQUE TRANSACTION==============================================
def charger_historique():
    try:
          with open(historique, "r") as file:
               data = json.load(file)
               return data
    except (FileNotFoundError, json.JSONDecodeError):
         return []
    
def sauvegarder_historique(history):
     with open(historique, "w") as file:
          json.dump(history, file, indent=4)

def ajout_transfert(numero, montant):
     history = charger_historique()

     transfert = {
          "numero" : numero,
          "montant" : montant,
          "statut" : False,
          "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
     }
 
     history.append(transfert)
     sauvegarder_historique(history)
     menu()

#==========================================AFICHER TRANSFERT============================================

def afficher_historique():
    historique = charger_historique()

    if not historique:
        print("Aucune transaction effectuée.")
        return

    print("------ Historique des transactions ------")
    for i, t in enumerate(historique, start=1):
        print(f"{i}. {t['date']} | {t['numero']} | {t['montant']} F | Transfert annuler :{t["statut"]}")
    
     

#================================ACHAT FORFAIT==========================================================
def pass_1():
    global solde_om
    cout = 500
    print("vous aller acheter le pass jour 100M0 a 500F avec votre compte orange money")
    while True:
        code = input("veuillez saisir votre code secret pour confirmer: ")
        if code != code_secret:
             print(f"Code invalide.")
        elif code == code_secret:
             print(f"Vous avez activer le pass jour 100MO a : {cout} ")
             solde_om -= cout
             sauvegarder_solde(solde_om)
             print(f"Nouveau Solde :{charger_solde()}")
             break
        else:
             print("erreur veuiller ressayer")

             

def pass_2():
    global solde_om
    cout = 1000
    print("vous aller acheter le pass jour 500M0 a 1000F avec votre compte orange money")
    while True:
        code = input("veuillez saisir votre code secret pour confirmer: ")
        if code != code_secret:
             print(f"Code invalide.")
        elif code == code_secret:
             print(f"Vous avez activer le pass jour 500MO a : {cout}")
             solde_om -= cout
             sauvegarder_solde(solde_om)
             print(f"Nouveau Solde :{charger_solde()}")
             break
        else:
             print("erreur veuiller ressayer")


def pass_3():
    global solde_om
    cout = 2000
    print("vous aller acheter le pass jour 1G0 a 2000F avec votre compte orange money")
    while True:
        code = input("veuillez saisir votre code secret pour confirmer: ")
        if code != code_secret:
             print(f"Code invalide.")
        elif code == code_secret:
             print("Vous avez activer le pass jour 500MO a 1000F")
             solde_om -= cout
             sauvegarder_solde(solde_om)
             print(f"Nouveau Solde :{charger_solde()}")
             break
        else:
             print("erreur veuiller ressayer")


#=====================================CODE USSD====================================================
def ussd_code():
    code_ussd = "#144#"
    saisie_user = ""
    while True:
         saisie_user = input("Saisir le code USSD: ").strip()
         if saisie_user == code_ussd:
             menu()
             return
         else:
              print("veuiller saisir un code valide")
              


#========================================CHOIX FORFAIT=================================================
def choix_pass():
  

    while True:
        print("1- pass 100 Mo a 500 F")
        print("2: pass 500 Mo a 1000 F")
        print("3: passe 1 Go a 2000 F")
        print("9: Retour au menu")
        print("5: Quitter")
    
        choix = ""
        choix = input("entrez votre choix: ")
        if choix == "1":
            pass_1()
        elif choix == "2":
                pass_2()
        elif choix == "3":
                pass_3()
        elif choix == "9":
                return menu()
        elif choix == "5":
                exit()
        else:
            print("erreur veuiller entrez les chiffres en 1 rt 5")

#=======================================CHOIX MENU PRINCIPAL========================================================
def menu_solde():
     
     ussd_code()

    
     while True:
            choix = ""
            choix = input("Entrez votre choix: ")
            if choix == "1":
                print(f"votre solde est : {solde_om}")
                menu()
                continue
            if choix == "2":
                choix_pass()
            elif choix == "3":
                Effectuer_transfert()
            elif choix == "4":
                 annulation_transfert()
            elif choix == "5":
                 afficher_historique()
            elif choix == "0":
                    exit()
            else:
                print("Votre choix est invalide veuillez saisir les chiffres et 1 et 3")
menu_solde()
 







