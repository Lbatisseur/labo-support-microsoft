Import-Module ActiveDirectory
"=== Test : 6 mauvais mots de passe pour amartin (seuil = 5) ==="
1..6 | ForEach-Object { try { (New-Object DirectoryServices.DirectoryEntry("LDAP://dc01","LAB\amartin","Faux123!")).RefreshCache() } catch {} }
Start-Sleep 3
"--- Search-ADAccount -LockedOut ---"
Search-ADAccount -LockedOut | Format-Table Name, SamAccountName, LockedOut -AutoSize
"--- Get-ADUser amartin ---"
Get-ADUser amartin -Properties LockedOut, badPwdCount, LastBadPasswordAttempt | Format-List SamAccountName, LockedOut, badPwdCount, LastBadPasswordAttempt
"--- Dernier événement 4740 (journal Security) ---"
$e = Get-WinEvent -FilterHashtable @{LogName='Security'; Id=4740} -MaxEvents 1
"Date (UTC VM)       : " + $e.TimeCreated
"Compte verrouillé   : " + $e.Properties[0].Value
"Caller Computer Name: " + $e.Properties[1].Value
"--- Déverrouillage (geste support) ---"
Unlock-ADAccount amartin
Get-ADUser amartin -Properties LockedOut | Format-List SamAccountName, LockedOut
