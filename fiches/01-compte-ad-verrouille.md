# Fiche 01 — Compte Active Directory verrouillé

| | |
|---|---|
| **Priorité** | P3 : un utilisateur bloqué, contournement impossible |
| **Périmètre** | Active Directory sur site (`lab.local`) |
| **Temps de résolution** | 5 min |

## Symptôme

Alice Martin (`amartin`) appelle : « Mon mot de passe ne marche plus, je suis sûre de le taper correctement. »

## Diagnostic

1. **Vérifier l'identité de l'appelant** avant toute action : rappel sur son numéro connu, ou confirmation par son manager.
2. Confirmer le verrouillage :
   ```powershell
   Search-ADAccount -LockedOut | Select-Object Name, SamAccountName
   Get-ADUser amartin -Properties LockedOut, badPwdCount, LastBadPasswordAttempt
   ```
   Dans l'interface : ADUC → Alice Martin → Propriétés → onglet **Account** → « Unlock account. This account is currently locked out ».
3. Trouver **d'où** viennent les échecs : sur le contrôleur de domaine, Observateur d'événements → journal **Security** → événement **4740** (compte verrouillé). Le champ **Caller Computer Name** indique la machine qui a envoyé les mauvais mots de passe. Les événements **4625** donnent le détail de chaque échec.

## Cause

Cinq mots de passe faux de suite : c'est le seuil de la stratégie de verrouillage (GPO **Default Domain Policy** : seuil 5, durée 10 min).

Causes fréquentes en entreprise : un ancien mot de passe enregistré sur un téléphone (messagerie), un lecteur réseau mappé, une tâche planifiée ou une session RDP restée ouverte. C'est le Caller Computer Name qui oriente vers la bonne.

## Résolution

1. ADUC → Alice Martin → Propriétés → **Account** → cocher **Unlock account** → OK.
   ⚠️ La fenêtre de propriétés ne se rafraîchit pas : la fermer et la rouvrir avant de conclure.
2. Si l'utilisateur a oublié son mot de passe : **Reset Password**, avec « User must change password at next logon » coché.
3. Si le Caller Computer Name pointe vers un appareil : supprimer le mot de passe enregistré sur cet appareil, sinon le compte se reverrouille.

## Prévention

- Seuil de verrouillage raisonnable (5 à 10) : ni 0 (aucune protection contre la force brute), ni 3 (trop d'appels au support).
- Réinitialisation en libre-service (SSPR) pour que l'utilisateur se débloque seul.

## Preuves

- Sortie réelle du test complet (verrouillage, `Search-ADAccount`, événement 4740, déverrouillage) : [`preuves/dc01-test-verrouillage.md`](../preuves/dc01-test-verrouillage.md)
- Stratégie de verrouillage du domaine : [`preuves/dc01-domaine-utilisateurs.md`](../preuves/dc01-domaine-utilisateurs.md)
- Scripts : `scripts/verrouiller.ps1`, `scripts/preuves/dc01-test-verrouillage.ps1`
