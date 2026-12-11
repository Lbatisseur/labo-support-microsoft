# Preuves : poste pc01 joint au domaine

Sortie réelle sur pc01 (Windows 11), 11/12/2026 vers 2h55 (heure de Paris).

```text
=== Poste pc01 : appartenance au domaine ===


Name         : PC01
Domain       : lab.local
PartOfDomain : True



=== Canal sécurisé avec le domaine ===
Test-ComputerSecureChannel : True
=== Contrôleur de domaine trouvé par le poste ===
           DC: \\dc01.lab.local
      Address: \\10.0.1.4
     Dom Guid: 221feeb6-1975-4480-8f18-2335a3321675
     Dom Name: lab.local
  Forest Name: lab.local
 Dc Site Name: Default-First-Site-Name
Our Site Name: Default-First-Site-Name
        Flags: PDC GC DS LDAP KDC TIMESERV WRITABLE DNS_DC DNS_DOMAIN DNS_FOREST CLOSE_SITE FULL_SECRET WS DS_8 DS_9 DS_10 KEYLIST
The command completed successfully
=== DNS configuré sur le poste ===

InterfaceAlias ServerAddresses
-------------- ---------------
Ethernet       {10.0.1.4}     



Name      IPAddress
----      ---------
lab.local 10.0.1.4 


=== Groupe local Utilisateurs du Bureau à distance ===

Name            ObjectClass PrincipalSource
----            ----------- ---------------
LAB\GRP-Support Group       ActiveDirectory


```
