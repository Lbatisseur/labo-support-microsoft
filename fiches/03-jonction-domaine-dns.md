# Fiche 03 — Joindre un poste au domaine : le DNS d'abord

| | |
|---|---|
| **Priorité** | P3 : un nouveau poste à préparer |
| **Périmètre** | Poste Windows 11, DNS, Active Directory |
| **Temps de résolution** | 15 min |

## Symptôme

Un nouveau poste (`pc01`) doit rejoindre le domaine `lab.local`. Erreur classique quand le DNS est mal réglé :

> An Active Directory Domain Controller (AD DC) for the domain "lab.local" could not be contacted.

## Diagnostic

1. Sur le poste : `ipconfig /all` → ligne **DNS Servers**. Elle doit afficher l'adresse du contrôleur de domaine (`10.0.1.4`), et pas un DNS public ou celui de la box.
2. `nslookup lab.local` doit répondre avec l'adresse du DC.
3. Si ce n'est pas le cas, le poste ne sait pas trouver le domaine : il ne peut pas localiser le DC.

## Cause

En Active Directory, les postes trouvent le contrôleur de domaine **par le DNS**. Un poste qui utilise un DNS externe ne voit pas la zone `lab.local`.

## Résolution

1. Faire pointer le DNS du poste vers le DC. Dans Azure, cela se règle **sur la carte réseau de la VM** (et pas dans Windows) : script `deploy-lab.sh dns`.
2. Vérifier avec `ipconfig /all` et `nslookup lab.local`.
3. `sysdm.cpl` → **Modifier** → Membre d'un domaine : `lab.local` → identifiants d'un compte du domaine → redémarrage.
4. Contrôle côté serveur :
   ```powershell
   Get-ADComputer pc01
   ```
   Le compte ordinateur arrive dans le conteneur **Computers**, où aucune GPO ne peut être liée : le déplacer dans une OU.

## Pièges rencontrés

| Erreur | Cause |
|---|---|
| « Windows cannot find 'sysdm.cp1' » | Chiffre **1** tapé au lieu de la lettre **l** (`.cpl` = module du Panneau de configuration) |
| « The user name or password is incorrect » | `LAB/labadmin` avec `/` au lieu de `\` ; le format `labadmin@lab.local` évite l'erreur |
| Windows redemande des identifiants pour lab.local | Session ouverte en compte **local** (`pc01\labadmin`), qui ne peut pas lire l'annuaire |

## Prévention

- Distribuer le DNS du DC par DHCP (ou, dans Azure, au niveau du réseau virtuel ou de la carte réseau).
- Préparer les postes avec une procédure écrite, ou automatiser avec Autopilot / Intune.

## Preuves

- `captures/05-pc01-dns-ipconfig-nslookup.png`
- `captures/07-aduc-pc01-dans-computers.png`
