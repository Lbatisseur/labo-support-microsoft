Import-Module ActiveDirectory
"=== Domaine ==="
Get-ADDomain | Format-List DNSRoot, NetBIOSName, DomainMode, PDCEmulator, InfrastructureMaster
"=== Services du contrôleur de domaine ==="
Get-Service NTDS, DNS, Netlogon, Kdc | Format-Table Name, Status, DisplayName -AutoSize
"=== Unités d'organisation ==="
Get-ADOrganizationalUnit -Filter * | Sort-Object Name | Format-Table Name, DistinguishedName -AutoSize
"=== Zones DNS ==="
Get-DnsServerZone | Format-Table ZoneName, ZoneType, IsDsIntegrated, IsReverseLookupZone -AutoSize
