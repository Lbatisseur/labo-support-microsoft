<#
.SYNOPSIS
  Crée les OU, les groupes de sécurité et les utilisateurs du labo à partir d'un CSV.
.EXAMPLE
  .\New-LabUsers.ps1 -CsvPath .\users.csv
  .\New-LabUsers.ps1 -CsvPath .\users.csv -WhatIf    # simulation, rien n'est créé
#>
[CmdletBinding(SupportsShouldProcess)]
param(
    [Parameter(Mandatory)] [string] $CsvPath
)

Import-Module ActiveDirectory

$domainDN  = (Get-ADDomain).DistinguishedName      # ex. DC=lab,DC=local
$upnSuffix = (Get-ADDomain).DNSRoot                # ex. lab.local
$users     = Import-Csv -Path $CsvPath

# Mot de passe de départ, commun à tous : l'utilisateur devra le changer à la 1re connexion.
$initialPw = Read-Host -AsSecureString "Mot de passe initial des utilisateurs"

foreach ($service in ($users.Service | Sort-Object -Unique)) {
    $ouDN = "OU=$service,$domainDN"
    if (-not (Get-ADOrganizationalUnit -Filter "DistinguishedName -eq '$ouDN'")) {
        New-ADOrganizationalUnit -Name $service -Path $domainDN
        Write-Host "OU créée : $service"
    }
}

foreach ($u in $users) {
    $ouDN = "OU=$($u.Service),$domainDN"

    if (-not (Get-ADGroup -Filter "Name -eq '$($u.Groupe)'")) {
        New-ADGroup -Name $u.Groupe -GroupScope Global -GroupCategory Security -Path $ouDN
        Write-Host "Groupe créé : $($u.Groupe)"
    }

    if (Get-ADUser -Filter "SamAccountName -eq '$($u.Login)'") {
        Write-Host "Déjà présent, ignoré : $($u.Login)"
        continue
    }

    New-ADUser -Name "$($u.Prenom) $($u.Nom)" `
        -GivenName $u.Prenom -Surname $u.Nom `
        -SamAccountName $u.Login -UserPrincipalName "$($u.Login)@$upnSuffix" `
        -Department $u.Service -Path $ouDN `
        -AccountPassword $initialPw -ChangePasswordAtLogon $true -Enabled $true

    Add-ADGroupMember -Identity $u.Groupe -Members $u.Login
    Write-Host "Utilisateur créé : $($u.Login) -> $($u.Groupe)"
}
