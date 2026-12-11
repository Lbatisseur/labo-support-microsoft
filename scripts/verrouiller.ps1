# Test du verrouillage : envoie 6 mauvais mots de passe pour amartin (seuil = 5), puis liste les comptes verrouillés.
# À lancer sur dc01, dans un labo uniquement.
1..6 | ForEach-Object { try { (New-Object DirectoryServices.DirectoryEntry("LDAP://dc01","LAB\amartin","Faux123!")).RefreshCache() } catch {} }
Search-ADAccount -LockedOut | Select-Object Name, SamAccountName
