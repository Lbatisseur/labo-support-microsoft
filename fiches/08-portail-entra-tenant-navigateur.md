# Fiche 08 — « Le portail Entra ne s'ouvre pas » : navigateur, compte et tenant

| | |
|---|---|
| **Priorité** | P4 : bloque l'administrateur, pas les utilisateurs |
| **Périmètre** | Portails Microsoft 365 / Entra / Azure |
| **Temps de résolution** | 5 min |

## Trois symptômes rencontrés en 5 minutes

| Symptôme | Cause | Résolution |
|---|---|---|
| « **Azure portal doesn't support your browser** » | Safari livré avec macOS 14.5, trop ancien pour le portail | Navigateur à jour (Firefox, Chrome, Edge) |
| Entra s'ouvre, mais en haut à droite : le **compte personnel** `@outlook…` | Session du compte personnel ouverte dans le navigateur → Entra ouvre le tenant créé avec l'abonnement Azure, pas le tenant Microsoft 365 | Fenêtre privée + compte professionnel `@nassim716.onmicrosoft.com` |
| **AADSTS50020** : « User account '…@nassim716…' … does not exist in tenant … The account needs to be added as an external user » | L'adresse de connexion contenait l'**ID du tenant Azure** : le compte a été présenté au mauvais tenant | Forcer le tenant dans l'adresse : `entra.microsoft.com/nassim716.onmicrosoft.com` |

## Méthode

1. **Navigateur** : version prise en charge ? Essai en **navigation privée** (écarte le cache, les extensions et les sessions ouvertes).
2. **Compte** : en haut à droite, le compte affiché est-il le compte **professionnel** ?
3. **Tenant** : le nom de l'organisation et l'**ID de locataire** sont-ils ceux du bon client ?
4. **Codes AADSTS** : ce sont les codes d'erreur de connexion Entra. Les plus fréquents au support :

| Code | Signification |
|---|---|
| AADSTS50020 | Compte absent du tenant visé (mauvais tenant, ou invité non ajouté) |
| AADSTS50126 | Identifiant ou mot de passe incorrect |
| AADSTS50053 | Compte verrouillé (trop de tentatives) |
| AADSTS50076 / 50079 | MFA requis / inscription MFA requise |
| AADSTS53003 | Accès bloqué par une stratégie d'accès conditionnel |

## Pourquoi c'est important chez un prestataire

Un technicien gère souvent **plusieurs tenants** (plusieurs clients, un tenant de test). **Avant toute modification, on vérifie le compte et le tenant affichés en haut à droite.** Une règle appliquée dans le mauvais tenant, c'est un incident chez le mauvais client.

## Rôles : le moindre privilège

Le compte utilisé ici est **Administrateur général** : il peut tout faire, on le réserve donc à 2 ou 3 personnes. Un technicien N1 reçoit plutôt **Administrateur du support technique** (réinitialiser des mots de passe, débloquer des comptes) ou **Administrateur de licences**.
