# Applique les GPO tout de suite et affiche la stratégie de verrouillage du domaine.
gpupdate /force
Get-ADDefaultDomainPasswordPolicy | Select-Object LockoutThreshold, LockoutDuration
