# Preuves : test du verrouillage de compte

6 mauvais mots de passe envoyés pour `amartin` (seuil = 5), puis diagnostic et déverrouillage. Sortie réelle, dc01, 11/12/2026 2h53 (heure de Paris ; la VM est en UTC).

```text
=== Test : 6 mauvais mots de passe pour amartin (seuil = 5) ===
--- Search-ADAccount -LockedOut ---

Name         SamAccountName LockedOut
----         -------------- ---------
Alice Martin amartin             True


--- Get-ADUser amartin ---


SamAccountName         : amartin
LockedOut              : True
badPwdCount            : 5
LastBadPasswordAttempt : 12/11/2026 1:53:28 AM



--- Dernier événement 4740 (journal Security) ---
Date (UTC VM)       : 12/11/2026 01:53:28
Compte verrouillé   : amartin
Caller Computer Name: dc01
--- Déverrouillage (geste support) ---


SamAccountName : amartin
LockedOut      : False



```
