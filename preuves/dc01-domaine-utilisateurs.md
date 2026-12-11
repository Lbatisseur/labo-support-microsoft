# Preuves : contrôleur de domaine dc01

Sorties réelles des commandes PowerShell, lancées le 11/12/2026 vers 2h50 (heure de Paris) sur dc01 via `az vm run-command`. Scripts : `scripts/preuves/`.

```text
=== Domaine ===


DNSRoot              : lab.local
NetBIOSName          : LAB
DomainMode           : Windows2016Domain
PDCEmulator          : dc01.lab.local
InfrastructureMaster : dc01.lab.local



=== Services du contrôleur de domaine ===

Name      Status DisplayName                     
----      ------ -----------                     
DNS      Running DNS Server                      
Kdc      Running Kerberos Key Distribution Center
Netlogon Running Netlogon                        
NTDS     Running Active Directory Domain Services


=== Unités d'organisation ===

Name               DistinguishedName                    
----               -----------------                    
Commercial         OU=Commercial,DC=lab,DC=local        
Domain Controllers OU=Domain Controllers,DC=lab,DC=local
SUPPORT            OU=SUPPORT,DC=lab,DC=local           


=== Zones DNS ===

ZoneName         ZoneType IsDsIntegrated IsReverseLookupZone
--------         -------- -------------- -------------------
_msdcs.lab.local Primary            True               False
0.in-addr.arpa   Primary           False                True
127.in-addr.arpa Primary           False                True
255.in-addr.arpa Primary           False                True
lab.local        Primary            True               False


=== Utilisateurs (OU Commercial et SUPPORT) ===

SamAccountName Name         Department Enabled Groupes       
-------------- ----         ---------- ------- -------       
amartin        Alice Martin Commercial    True GRP-Commercial
bfavre         Bruno Favre  Commercial    True GRP-Commercial
crochat        Chloe rochat               True GRP-Support   
dmuller        David Muller Support       True GRP-Support   
ebonvin        Emma Bonvin  Support      False GRP-Support   


=== Membres des groupes ===
GRP-Commercial : amartin, bfavre
GRP-Support : crochat, dmuller, ebonvin
=== Stratégie de mot de passe et de verrouillage du domaine ===


MinPasswordLength        : 7
ComplexityEnabled        : True
PasswordHistoryCount     : 24
LockoutThreshold         : 5
LockoutDuration          : 00:10:00
LockoutObservationWindow : 00:10:00



=== Compte ordinateur du poste ===


Name                   : pc01
DistinguishedName      : CN=pc01,CN=Computers,DC=lab,DC=local
OperatingSystem        : Windows 11 Pro
OperatingSystemVersion : 10.0 (26100)
whenCreated            : 12/10/2026 11:20:55 PM



```
