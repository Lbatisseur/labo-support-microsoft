# Fiche 05 — Microsoft 365 : identifiant mal orthographié (changement d'UPN)

| | |
|---|---|
| **Priorité** | P4 : demande courante |
| **Périmètre** | Microsoft 365, Entra ID |
| **Temps de résolution** | 5 min, plus le suivi auprès de l'utilisateur |

## Symptôme

Sophie Rey a été créée avec l'identifiant **`sophi.rey@nassim716.onmicrosoft.com`** (il manque le « e »).

Le même geste sert quand quelqu'un change de nom (mariage, divorce) ou en cas de faute de frappe à la création.

## Diagnostic

Centre d'administration Microsoft 365 → **Utilisateurs actifs** : la colonne « Nom d'utilisateur » montre l'erreur.

## Résolution

1. Utilisateurs actifs → **Sophie Rey** → **Gérer le nom d'utilisateur et l'adresse e-mail**.
2. Remplacer `sophi.rey` par `sophie.rey` → **Enregistrer**.
3. Corriger aussi le **nom d'affichage** si besoin (« Gérer les infos de contact »).

## Ce qu'il faut dire à l'utilisateur

- **L'ancienne adresse reste un alias** : les e-mails envoyés à `sophi.rey@` arrivent toujours.
- Il faut **se reconnecter partout** avec le nouvel identifiant : Outlook, Teams, OneDrive, et les applications du téléphone. Sans prévenir, l'utilisateur rappellera le support.

## Prévention

- Créer les comptes à partir d'un **modèle** ou d'un **script** (comme `scripts/New-LabUsers.ps1` côté AD) plutôt qu'à la main.
- Faire vérifier l'identifiant par une deuxième personne avant d'envoyer les accès.
