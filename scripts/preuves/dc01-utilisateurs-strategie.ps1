Import-Module ActiveDirectory
"=== Utilisateurs (OU Commercial et SUPPORT) ==="
Get-ADUser -Filter * -Properties Department, Enabled, MemberOf |
  Where-Object { $_.DistinguishedName -match 'OU=(Commercial|SUPPORT)' } |
  Sort-Object SamAccountName |
  Format-Table SamAccountName, Name, Department, Enabled, @{n='Groupes';e={($_.MemberOf | ForEach-Object { ($_ -split ',')[0] -replace 'CN=' }) -join ', '}} -AutoSize
"=== Membres des groupes ==="
foreach ($g in 'GRP-Commercial','GRP-Support') { "$g : " + ((Get-ADGroupMember $g | Select-Object -Expand SamAccountName) -join ', ') }
"=== Stratégie de mot de passe et de verrouillage du domaine ==="
Get-ADDefaultDomainPasswordPolicy | Format-List MinPasswordLength, ComplexityEnabled, PasswordHistoryCount, LockoutThreshold, LockoutDuration, LockoutObservationWindow
"=== Compte ordinateur du poste ==="
Get-ADComputer pc01 -Properties OperatingSystem, OperatingSystemVersion, whenCreated | Format-List Name, DistinguishedName, OperatingSystem, OperatingSystemVersion, whenCreated
