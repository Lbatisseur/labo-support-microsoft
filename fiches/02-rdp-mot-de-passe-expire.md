# Fiche 02 — Connexion Bureau à distance refusée : « votre mot de passe a expiré »

| | |
|---|---|
| **Priorité** | P3 : un utilisateur ne peut pas travailler à distance |
| **Périmètre** | Active Directory + Bureau à distance (RDP) sur poste Windows 11 |
| **Temps de résolution** | 5 min |

## Symptôme

David Muller (`dmuller`), nouvel arrivant, se connecte en Bureau à distance sur `pc01` et obtient :

> **[0x1207]** La connexion a été arrêtée, car votre mot de passe a expiré. Mettez le mot de passe à jour et réessayez.

Son mot de passe vient pourtant d'être créé.

## Diagnostic

1. ADUC → David Muller → onglet **Account** : la case **« User must change password at next logon »** est cochée.
2. Pour Windows, cette case signifie « mot de passe expiré d'office » : le message est donc logique.
3. Le poste utilise **NLA** (Network Level Authentication) : le client RDP doit s'authentifier **avant** l'ouverture de la session. À ce stade, il n'y a aucun écran pour changer le mot de passe, donc la connexion est refusée.

## Cause

Un compte avec changement de mot de passe obligatoire ne peut pas ouvrir sa **première** session en RDP avec NLA.

## Résolution

Choisir l'une de ces solutions :

- **Première connexion sur un poste physique** du domaine : Windows propose alors le changement de mot de passe.
- **Portail de réinitialisation en libre-service (SSPR)**, si le compte est synchronisé avec Entra ID.
- **Labo uniquement** : décocher la case dans ADUC (c'est ce qui a été fait ici). En production, on évite, car l'utilisateur garderait un mot de passe connu du support.

Après la connexion, vérifier que l'utilisateur est bien le bon et qu'il a ses groupes :

```
whoami
whoami /groups | findstr GRP
```

Résultat attendu : `lab\dmuller` et `LAB\GRP-Support`.

## Prévention

- Procédure d'arrivée : première connexion sur site, ou SSPR activé avant la première connexion à distance.
- Autoriser le Bureau à distance par **groupe** (`GRP-Support` dans « Utilisateurs du Bureau à distance ») plutôt que par personne.

## À savoir

- Windows 11 n'accepte **qu'une session à distance à la fois** : une nouvelle connexion ferme l'autre (code **0x0B08**). Pour plusieurs sessions simultanées, il faut un serveur avec le rôle Remote Desktop Services.
