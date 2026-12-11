"=== Poste pc01 : appartenance au domaine ==="
Get-CimInstance Win32_ComputerSystem | Format-List Name, Domain, PartOfDomain
"=== Canal sécurisé avec le domaine ==="
"Test-ComputerSecureChannel : " + (Test-ComputerSecureChannel)
"=== Contrôleur de domaine trouvé par le poste ==="
nltest /dsgetdc:lab.local
"=== DNS configuré sur le poste ==="
Get-DnsClientServerAddress -AddressFamily IPv4 | Where-Object ServerAddresses | Format-Table InterfaceAlias, ServerAddresses -AutoSize
Resolve-DnsName lab.local -Type A | Format-Table Name, IPAddress -AutoSize
"=== Groupe local Utilisateurs du Bureau à distance ==="
Get-LocalGroupMember -SID S-1-5-32-555 | Format-Table Name, ObjectClass, PrincipalSource -AutoSize
