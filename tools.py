import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics.pairwise import cosine_similarity
from surprise.model_selection import train_test_split
from surprise import Reader, Dataset, SVD
from surprise.model_selection import GridSearchCV
from surprise import accuracy
import os

#================================== CHARGEMENT DES DONNÉES ================================

def load_data():
    """
    Charge les fichiers CSV bruts, nettoie les doublons/colonnes inutiles
    et fusionne le tout dans un DataFrame global unique : df_complet
    """
    #Chargement
    DATA_DIR = 'data_kaggle'
    df_places = pd.read_csv(os.path.join(DATA_DIR, 'tourism_with_id.csv'))
    df_ratings = pd.read_csv(os.path.join(DATA_DIR, 'tourism_rating.csv'))
    df_users = pd.read_csv(os.path.join(DATA_DIR, 'user.csv'))

    #nettoyage
    colonnes_a_supprimer = ['Unnamed: 11', 'Unnamed: 12', 'Coordinate', 'Description']
    colonnes_presentes = [c for c in colonnes_a_supprimer if c in df_places.columns]
    df_places = df_places.drop(columns=colonnes_presentes)
    df_ratings = df_ratings.drop_duplicates()

    #Fusion (Merge)
    df_intermediaire = pd.merge(df_ratings, df_places[['Place_Id', 'Place_Name', 'Category', 'City', 'Price', 'Rating']], on='Place_Id', how='left')
    df_complet = pd.merge(df_intermediaire, df_users[['User_Id', 'Location', 'Age']], on='User_Id', how='left')
    df_complet = df_complet.rename(columns={
        'Place_Ratings': 'User_Rating',
        'Rating': 'Global_Rating', 
        'Location': 'User_Location'
    })
    ordre_sur_mesure = [
        'User_Id', 'Age', 'Global_Rating', 'User_Rating', 
        'Place_Id', 'Place_Name', 'Category', 'City', 'Price', 'User_Location'
    ]
    df_complet = df_complet[ordre_sur_mesure]

    return df_places, df_ratings, df_users, df_complet


#definition du catalogue des lieux uniques sans doublons : df_poi
colonnes_lieux = ['Place_Id', 'Place_Name', 'Category', 'City', 'Price', 'Global_Rating']
df_places, df_ratings, df_users, df_complet = load_data()
df_poi = df_complet[colonnes_lieux].drop_duplicates(subset=['Place_Id']).reset_index(drop=True)


# Matrice de SIMILARITÉ (One hot encoding + Cosine Similarity)
scaler = MinMaxScaler()
df_encoded = pd.get_dummies(df_poi[['Category', 'City']])
df_encoded[['Price_norm', 'Rating_norm']] = scaler.fit_transform(df_poi[['Price', 'Global_Rating']])
matrice_similarite = cosine_similarity(df_encoded)

 #

#================================== FILTRAGE PAR CONTENU ================================


def filtrage_contenu(df_poi, matrice_similarite, nom_du_lieu, top_n=5):
    """
    Recherche et renvoie les lieux les plus similaires à un lieu donné 
    en triant les scores de la matrice de similarité (One hot encoding / Cos Similarity).
    """
    # On cherche si le lieu existe bien dans notre catalogue (df_poi)
    if nom_du_lieu not in df_poi['Place_Name'].values:
        print(f" Désolé, le lieu '{nom_du_lieu}' est introuvable dans la base.")
        return None
    
    #On récupère l'index de ce lieu, puis les scores de ressemblance de ce lieu
    idx = df_poi[df_poi['Place_Name'] == nom_du_lieu].index[0]
    scores_du_lieu = list(enumerate(matrice_similarite[idx]))
    
    #On trie ces scores du plus grand au plus petit
    scores_tries = sorted(scores_du_lieu, key=lambda x: x[1], reverse=True)
    
    #On prend les meilleures recommandations
    # On commence à 1 et pas à 0, car l'index 0 c'est le lieu lui-même (score de 1.0) !
    top_indices = [i[0] for i in scores_tries[1:top_n+1]]
    top_scores = [i[1] for i in scores_tries[1:top_n+1]]
    
    #On affiche proprement le résultat en allant chercher les vrais noms
    df_fitr_contenue = df_poi.iloc[top_indices].copy()
    df_fitr_contenue['Similarity_Score'] = top_scores
    
    return df_fitr_contenue, top_scores


#================================== FILTRAGE COLLABORATIF ================================

#Fonction d'entrainement du modèle de filtrage collaboratif (SVD)
def train_model_collab(df_ratings, test_size=0.2):
    """    
    PREPARATION SURPRISE ET ENTRAÎNEMENT
    Prend le DataFrame des notes, le convertit au format requis par 
    la librairie Surprise (Reader/Dataset) et entraîne l'algorithme SVD.
    """
    # On définit l'échelle des notes (de 1 à 5) pour que l'algorithme SVD connaisse les limites du dataset et ne prédise pas de notes aberrantes.
    reader = Reader(rating_scale=(1, 5))

    #Dataset : on lui donne les 3 colonnes nécessaires et le reader pour l'échelle des notes
    # chaque ligne = (User_Id); chaque colonne = un lieu (Place_Id);chaque case = une note (Place_Ratings)
    data = Dataset.load_from_df(df_ratings[['User_Id', 'Place_Id', 'Place_Ratings']], reader)

    #Construction du trainset 80% et du testset 20% pour évaluer la qualité du modèle
    #random_state=42 pour garantir la le meme tirage random a la reexecution
    trainset, testset = train_test_split(data, test_size=test_size, random_state=42)

    print("[TRAINSET] - Aperçu des 10 premières lignes du jeu d'entraînement :")
    print("Utilisateur | Lieu | Note")
    print("-" * 30)
    for i, (u_interne, i_interne, note) in enumerate(trainset.all_ratings()):
        if i >= 10: 
            break
        vrai_user_id = trainset.to_raw_uid(u_interne)
        vrai_item_id = trainset.to_raw_iid(i_interne)
        print(f"{vrai_user_id:<12} | {vrai_item_id:<4} | {note}")
    print("-" * 50 + "\n")
    
    print(" [TESTSET] - Aperçu des 10 premières lignes cachées pour le test :")
    print("-" * 30)
    for test in testset[:10]:
        vrai_user_id_test = test[0]
        vrai_item_id_test = test[1]
        note_test = test[2]
        print(f"{vrai_user_id_test:<12} | {vrai_item_id_test:<4} | {note_test}")
    print("-" * 50 + "\n")
    param_grid = {
        'n_factors': [10, 20, 30],    #nb de filtrs caché     
        'lr_all': [0.0005, 0.001, 0.0015], #vitesse d'apprentissage   
        'reg_all': [0.4, 0.6, 0.8], #La Régularisation pour éviter le surapprentissage
        'random_state': [42] #bloque le hazard
    }
    print("[GRIDSEARCH] - Recherche des meilleurs réglages en cours...")
    
    # On nettoie le bout de ligne qui plantait, on garde le GridSearchCV tout simple :
    gs = GridSearchCV(SVD, param_grid, measures=['rmse'], cv=3, n_jobs=-1)
    gs.fit(data)
    print(f" Meilleurs paramètres trouvés : {gs.best_params['rmse']}")
    print("-" * 50 + "\n")

    model_eval = gs.best_estimator['rmse']
    model_eval.fit(trainset)
    
    #Prédiction sur la partie Test cachée
    predictions = model_eval.test(testset)
    print(" [PREDICTIONS] - Comparaison des 10 premières devinettes de l'IA :")
    print("Utilisateur | Lieu | Vraie Note | Note Prédite | Écart")
    print("-" * 56)
    for pred in predictions[:10]:
        vrai_user = pred.uid
        vrai_item = pred.iid
        note_reelle = pred.r_ui
        note_predite = pred.est
        # On calcule l'écart pour montrer si l'IA était loin ou pas
        ecart = abs(note_reelle - note_predite)
        
        # Affichage propre et aligné (arrondi à 2 chiffres après la virgule)
        print(f"{vrai_user:<12} | {vrai_item:<4} | {note_reelle:<10} | {note_predite:<12.2f} | {ecart:.2f}")
    print("-" * 50 + "\n")
    
    #Calcul du RMSE (Root Mean Squared Error) ou le taux d'erreurs entre les notes prédites et les notes réelles du testset
    print(" [SCORE FINAL]")
    print(f" Le taux d'erreurs du modèle :")
    score_rmse = accuracy.rmse(predictions)
    
    return model_eval, score_rmse


#Fonction du modèle de filtrage collaboratif (SVD) 
def filtrage_collaboratif(df_poi, df_rating, model_svd, user_id, n=5):
    """
    Prédit les notes des lieux non visités pour un utilisateur précis
    et renvoie le Top N de ses meilleures recommandations personnalisées (SVD).
    """
    #l'utilisateur existe-t-il dans la base ?
    if user_id not in df_rating['User_Id'].values:
        print(f" L'utilisateur {user_id} n'existe pas dans l'historique (Cold Start).")
        return None, None
        
    #Trouver les lieux déjà notés par cet utilisateur puis les lieux à prédire (non notés)
    lieux_deja_notes = df_rating[df_rating['User_Id'] == user_id]['Place_Id'].tolist()
    tous_les_lieux = df_poi['Place_Id'].tolist()
    lieux_non_notes = [id_lieu for id_lieu in tous_les_lieux if id_lieu not in lieux_deja_notes]
    
    #Demander au SVD d'estimer les notes sur ces lieux inconnus
    liste_predictions = []
    for id_lieu in lieux_non_notes:
        prediction = model_svd.predict(user_id, id_lieu)
        liste_predictions.append((id_lieu, prediction.est))
        
    #Trier du meilleur match au moins bon et prendre le Top N
    predictions_triees = sorted(liste_predictions, key=lambda x: x[1], reverse=True)
    top_n_predictions = predictions_triees[:n]
    top_indices = [item[0] for item in top_n_predictions]
    
    top_scores = [item[1] for item in top_n_predictions]

    #Construire le DataFrame final propre avec les noms des lieux
    df_recommandations = df_poi[df_poi['Place_Id'].isin(top_indices)].copy()
    df_recommandations['Predicted_Rating'] = df_recommandations['Place_Id'].map(dict(top_n_predictions))
    
    df_recommandations = df_recommandations.sort_values(by='Predicted_Rating', ascending=False).reset_index(drop=True)

    return df_recommandations, top_scores

#================================== MODELE HYBRIDE ================================
     
def recommandations_hybrides(user_id, model_svd, matrice_similarite, df_poi, df_ratings, df_historique, n=5):
    """
    Fusionne les modèles en un score pondéré pour chaque POI du catalogue,
    puis retourne le Top N.
    """
    #Récupérer le nombre d'interactions de cet utilisateur précis via le DataFrame des notes
    historique_user = df_historique[df_historique['User_Id'] == user_id]
    n_interact = len(historique_user)
    
    #Définition dynamique des poids (ajustée sans la météo/onboarding pour l'instant)
    if n_interact <= 3:
        w_pop, w_content, w_cf = 0.60, 0.40, 0.00
    elif n_interact < 15:
        w_pop, w_content, w_cf = 0.30, 0.30, 0.40
    else:
        w_pop, w_content, w_cf = 0.10, 0.10, 0.80     

    #Lieux déjà vus, on les exclut des recommandations
    lieux_deja_vus = set(historique_user['Place_Id'].unique())
    df_candidats = df_poi[~df_poi['Place_Id'].isin(lieux_deja_vus)].copy()
    tous_les_ids = df_candidats['Place_Id'].tolist()
        
    # BRIQUE A : Popularité 
    # Pour chaque poi candidat : score = Global_Rating / 5.0
    scores_pop = {}
    for _, row in df_candidats.iterrows():
        scores_pop[row['Place_Id']] = row['Global_Rating'] / 5.0
    
    # BRIQUE B : Filtrage par contenu
    # On appelle filtrage_contenu() sur le dernier lieu visité
    # Elle retourne un Top N — on transforme ça en {place_id: score}
    # Les lieux hors du Top N reçoivent un score de 0
    scores_content = {pid: 0.0 for pid in tous_les_ids}  # défaut = 0

    if w_content > 0 and n_interact > 0:
        dernier_lieu_name = (historique_user
                             .sort_values('Timestamp', ascending=False)
                             .iloc[0]['Place_Name'])

        # On demande un top_n large pour couvrir un max de candidats
        result_content = filtrage_contenu(
            df_poi, matrice_similarite, 
            nom_du_lieu=dernier_lieu_name, 
            top_n=len(df_poi)   #tous les lieux
        )

        if result_content is not None:
            df_cont, top_scores_cont = result_content
            # On construit le dictionnaire {place_id : similarity_score}
            for idx, row in df_cont.iterrows():
                pid = row['Place_Id']
                if pid in scores_content:
                    scores_content[pid] = row['Similarity_Score']  # déjà entre 0 et 1


    # BRIQUE C : Score Collaboratif (SVD)
    scores_svd = {pid: 0.0 for pid in tous_les_ids}  # défaut = 0

    if w_cf > 0:
        df_historique_rating = df_historique.copy()
        # !!!!! à completer apres quand on decidera des interactions et de la pondération des interactions (clic, like, etc) dans le score collaboratif
        notes_virtuelles = df_historique_rating['Interaction_Type'].map({
            'clic': 2.5, 
            'like': 5.0
        })    
        df_historique_rating['User_Rating'] = df_historique_rating['User_Rating'].fillna(notes_virtuelles)
        
        df_ratings_complet = pd.concat([
            df_ratings[['User_Id', 'Place_Id', 'Place_Ratings']].rename(columns={'Place_Ratings': 'User_Rating'}),            
            df_historique_rating[['User_Id', 'Place_Id', 'User_Rating']]
        ], ignore_index=True)
        df_ratings_complet = (df_ratings_complet
                            .sort_values('User_Rating', ascending=False)
                            .drop_duplicates(subset=['User_Id', 'Place_Id'])
                            .reset_index(drop=True))

        result_collab = filtrage_collaboratif(
            df_poi, df_ratings_complet, model_svd, 
            user_id=user_id, 
            n=len(df_candidats)  # tous les candidats, pas juste 5
        )

        if result_collab is not None:
            df_collab, top_scores_collab = result_collab
            for idx, row in df_collab.iterrows():
                pid = row['Place_Id']
                if pid in scores_svd:
                    note_predite = row['Predicted_Rating']          # entre 1 et 5
                    scores_svd[pid] = (note_predite - 1.0) / 4.0   # normalisé 0–1


    scores_finaux = {}
    for pid in tous_les_ids:
        scores_finaux[pid] = (
            w_pop     * scores_pop.get(pid, 0.0) +
            w_content * scores_content.get(pid, 0.0) +
            w_cf      * scores_svd.get(pid, 0.0)
        )

    # Top N final
    top_n_items = sorted(scores_finaux.items(), key=lambda x: x[1], reverse=True)[:n]
    top_ids = [item[0] for item in top_n_items]

    df_final = df_poi[df_poi['Place_Id'].isin(top_ids)].copy()
    df_final['Match_Score'] = df_final['Place_Id'].map(dict(top_n_items))

    return df_final.sort_values('Match_Score', ascending=False).reset_index(drop=True)