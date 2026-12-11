# Fiche 07 — Accès conditionnel : bloquer les connexions hors de Suisse et de France

| | |
|---|---|
| **Priorité** | Changement de sécurité planifié |
| **Périmètre** | Microsoft Entra ID P1 (inclus dans Microsoft 365 Business Premium) |
| **Temps de mise en place** | 30 min, test compris |

## Objectif

Sophie et Marc ne peuvent se connecter à Microsoft 365 **que depuis la Suisse ou la France**. Depuis tout autre pays : accès bloqué.

## Mise en place

1. **Désactiver les paramètres de sécurité par défaut** (Propriétés du locataire → Gérer les paramètres de sécurité par défaut). Ils sont incompatibles avec l'accès conditionnel : c'est un « tout ou rien », alors que l'accès conditionnel permet des règles fines.
2. **Emplacement nommé** `Pays autorisés CH-FR` : Suisse + France, déterminé par l'adresse IP. La case « pays inconnus » reste **décochée**.
3. **Stratégie `CA01 - Bloquer hors CH-FR`** :

| Réglage | Valeur |
|---|---|
| Utilisateurs | Inclure : Sophie, Marc — **Exclure : le compte administrateur (break-glass)** |
| Ressources cibles | Toutes les ressources |
| Réseau | Inclure : **N'importe quel réseau ou emplacement** — Exclure : `Pays autorisés CH-FR` |
| Accorder | **Bloquer l'accès** |
| État | Activé (en production : **Rapport uniquement** d'abord) |

**La règle en une phrase :** on inclut large (toutes les connexions), on exclut précis (CH et FR), et on bloque le reste.

## Pièges rencontrés

| Piège | Conséquence | Correction |
|---|---|---|
| Inclure « Tous les réseaux et emplacements **approuvés** » | Aucun emplacement approuvé n'existe : la règle ne s'applique **à aucune connexion**, sans le moindre message d'erreur | Inclure « **N'importe quel** réseau ou emplacement » |
| Activer directement en « Activé » en production | Risque de bloquer des utilisateurs légitimes (déplacement, télétravail à l'étranger) | « Rapport uniquement » quelques jours, puis analyse des journaux |
| Laisser la stratégie en « **Rapport uniquement** » | Vécu dans ce labo : la règle est évaluée mais **ne bloque rien**. Sophie s'est connectée « normalement », alors que la règle semblait en place | Vérifier la colonne **État** dans la liste des stratégies ; passer en **Activé** après la période d'observation |
| Oublier d'exclure un compte de secours | Une règle mal réglée peut bloquer **tous** les administrateurs | Toujours 1 ou 2 comptes **break-glass** exclus |

## Tests

| Test | Résultat attendu | Statut |
|---|---|---|
| Sophie depuis la France (navigateur privé) | Accès autorisé | ✅ Réussi (`captures/10-sophie-connexion-france-ok.png`), avec inscription MFA (Microsoft Authenticator) à la première connexion |
| Simulation **What If** : Sophie, France, navigateur (France retirée de l'emplacement) | CA01 → Bloquer l'accès | ✅ (`captures/12-whatif-ca01-bloquer.png`) |
| Vraie connexion de Sophie, France retirée de l'emplacement | « Accès impossible pour le moment », code **53003** | ✅ Bloquée (`captures/11-sophie-bloquee-acces-conditionnel.png`) |
| Journal de connexion | Échec 53003, onglet Accès conditionnel : CA01 = Échec | ✅ (`captures/13` à `15`) |

## Diagnostic côté support

Quand un utilisateur est bloqué :

1. Entra → **Journaux de connexion** → filtrer sur l'utilisateur → ligne en **échec**.
2. Onglet **Emplacement** : pays et adresse IP vus par Microsoft (un VPN change le pays perçu).
3. Onglet **Accès conditionnel** : quelle stratégie a bloqué (`CA01`, résultat **Échec**).
4. Outil **What If** (Accès conditionnel → Stratégies → What If) : simuler une connexion « Sophie, pays X » sans attendre un vrai blocage.

## Scénario réaliste pour Genève : le frontalier (testé)

Une entreprise genevoise n'autorise que la **Suisse**. Une employée frontalière se connecte depuis chez elle, en France : bloquée. Diagnostic : journal de connexion, pays **FR**, stratégie CA01. Correction validée par le responsable sécurité : ajout de la France à l'emplacement nommé, ou exception par groupe `GRP-Frontaliers`.

**Reproduit dans le labo** : France retirée de l'emplacement → Sophie bloquée (53003) → cause trouvée dans le journal de connexion → France remise → accès rétabli.

## Limites à connaître

- La géolocalisation se fait **par adresse IP** : un attaquant peut passer par un VPN situé en France. Le blocage par pays se combine toujours avec le **MFA**.
