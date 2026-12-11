# Labo support Microsoft : Active Directory + Microsoft 365 / Entra ID

Un labo monté en une nuit (10 → 11 décembre 2026) pour pratiquer les gestes d'un **support N1/N2 Microsoft** : sur site (Active Directory, poste Windows joint au domaine) et dans le cloud (Microsoft 365, Entra ID, accès conditionnel).

🎬 **Vidéo de démonstration (2 min)** : [`video/demo-labo-support-microsoft.mp4`](video/demo-labo-support-microsoft.mp4)

Chaque problème rencontré a été noté au fil de l'eau dans le [journal](journal.md), puis transformé en [fiche incident](fiches/) : **symptôme → diagnostic → cause → résolution → prévention**.

## Architecture

```mermaid
flowchart LR
  subgraph Azure["Azure — rg-lab-support (Suède Centre)"]
    subgraph VNet["Réseau 10.0.1.0/24"]
      DC["dc01 — Windows Server 2022<br/>AD DS + DNS<br/>lab.local / 10.0.1.4"]
      PC["pc01 — Windows 11 Pro<br/>joint au domaine<br/>DNS → 10.0.1.4"]
    end
    NSG["NSG : RDP autorisé<br/>depuis une seule IP"]
  end
  subgraph M365["Microsoft 365 Business Premium — tenant nassim716"]
    ENTRA["Entra ID<br/>utilisateurs cloud<br/>GRP-Licence-M365"]
    CA["Accès conditionnel<br/>CA01 : bloquer hors CH-FR"]
  end
  MAC["Poste d'admin (Mac)<br/>az CLI + client RDP"] --> NSG
  NSG --> DC
  NSG --> PC
  PC -- "Kerberos / DNS" --> DC
  MAC -- "portails admin" --> ENTRA
  ENTRA --- CA
```

## Ce qui a été fait

| Domaine | Réalisé | Preuve |
|---|---|---|
| **Infrastructure Azure** | 2 VM créées par script (`az` CLI), RDP filtré par IP, IP privée fixe du DC, DNS réglé sur la carte réseau, arrêt automatique | [`deploy-lab.sh`](deploy-lab.sh) |
| **Active Directory** | Forêt `lab.local`, OU par service, groupes `GRP-Commercial` / `GRP-Support`, création d'utilisateurs **par script depuis un CSV** (idempotent) | [preuves dc01](preuves/dc01-domaine-utilisateurs.md), [`New-LabUsers.ps1`](scripts/New-LabUsers.ps1) |
| **GPO** | Stratégie de verrouillage (5 essais, 10 min) dans la Default Domain Policy | [preuves](preuves/dc01-domaine-utilisateurs.md) |
| **Compte verrouillé** | Reproduction, détection (`Search-ADAccount`), origine (événement **4740**, Caller Computer Name), déverrouillage | [test réel](preuves/dc01-test-verrouillage.md), [fiche 01](fiches/01-compte-ad-verrouille.md) |
| **Gestes courants** | Réinitialisation avec changement forcé, désactivation, ajout à un groupe | [journal](journal.md) |
| **Poste client** | DNS vers le DC, jonction au domaine, Bureau à distance autorisé **par groupe** | [preuves pc01](preuves/pc01-jonction-domaine.md), [fiche 03](fiches/03-jonction-domaine-dns.md) |
| **Microsoft 365** | Tenant Business Premium, utilisateurs cloud, correction d'UPN, **licence par groupe** | [fiche 05](fiches/05-m365-changement-identifiant.md), [fiche 06](fiches/06-m365-licence-par-groupe.md) |
| **Entra ID** | Inscription MFA (Microsoft Authenticator), paramètres de sécurité par défaut → **accès conditionnel** par pays, compte break-glass exclu. **Blocage testé** (What If + vraie connexion) et diagnostiqué dans le journal de connexion | [fiche 07](fiches/07-acces-conditionnel-pays.md) |

## Fiches incident

| # | Fiche | Thème |
|---|---|---|
| 01 | [Compte AD verrouillé](fiches/01-compte-ad-verrouille.md) | Active Directory, événement 4740 |
| 02 | [RDP : « votre mot de passe a expiré » (0x1207)](fiches/02-rdp-mot-de-passe-expire.md) | NLA, changement de mot de passe obligatoire |
| 03 | [Jonction au domaine : le DNS d'abord](fiches/03-jonction-domaine-dns.md) | DNS, `sysdm.cpl`, compte ordinateur |
| 04 | [« Je n'ai pas accès » : vérifier le compte (`whoami`)](fiches/04-mauvais-compte-whoami.md) | Compte local / domaine, compte perso / pro |
| 05 | [Changement d'identifiant (UPN)](fiches/05-m365-changement-identifiant.md) | Microsoft 365 |
| 06 | [La licence par groupe ne s'applique pas](fiches/06-m365-licence-par-groupe.md) | Licences directes, propriétaires vs membres |
| 07 | [Accès conditionnel par pays](fiches/07-acces-conditionnel-pays.md) | Entra ID P1, break-glass, journaux de connexion |
| 08 | [Portail Entra : navigateur, compte et tenant](fiches/08-portail-entra-tenant-navigateur.md) | AADSTS50020, multi-tenant, moindre privilège |

Le [journal](journal.md) contient **40 incidents réels**, avec l'heure, le symptôme, la cause et la résolution.

## Captures

| Capture | Ce qu'elle montre |
|---|---|
| ![](captures/05-pc01-dns-ipconfig-nslookup.png) | pc01 : DNS 10.0.1.4 et résolution de `lab.local` |
| ![](captures/07-aduc-pc01-dans-computers.png) | ADUC : compte ordinateur pc01 dans `Computers` |
| ![](captures/09-m365-licence-par-groupe-3-25.png) | Licences attribuées **par le groupe** GRP-Licence-M365 |
| ![](captures/10-sophie-connexion-france-ok.png) | Sophie se connecte depuis la France : la stratégie CA01 la laisse passer |
| ![](captures/11-sophie-bloquee-acces-conditionnel.png) | Scénario frontalier : France retirée de l'emplacement autorisé, Sophie est **bloquée** |
| ![](captures/12-whatif-ca01-bloquer.png) | Outil **What If** : la simulation prévoit le blocage par CA01 |
| ![](captures/13-journal-connexion-sophie-53003.png) | Journal de connexion : échec **53003** |
| ![](captures/15-journal-onglet-acces-conditionnel.png) | Onglet Accès conditionnel : c'est **CA01** qui a bloqué |

## Reproduire le labo

```bash
az login --use-device-code
./deploy-lab.sh deploy   # réseau + 2 VM (environ 10 min)
# … promouvoir dc01 en contrôleur de domaine (lab.local), puis :
./deploy-lab.sh dns      # le DNS de pc01 pointe vers le DC
./deploy-lab.sh stop     # désalloue les VM : plus de facturation de calcul
./deploy-lab.sh delete   # supprime tout
```

Sur dc01 : `.\scripts\New-LabUsers.ps1 -CsvPath .\scripts\users.csv`

## Coûts et sécurité

- VM **désallouées** dès qu'elles ne servent pas, avec arrêt automatique en secours. Un arrêt depuis Windows ne suffit pas : la VM reste facturée.
- RDP ouvert **uniquement** depuis l'IP de l'administrateur (NSG). En production : Azure Bastion ou VPN, jamais de RDP exposé.
- Aucun mot de passe dans le dépôt (`.lab-password` est exclu par `.gitignore`).

## Prochaines étapes

- **Entra Connect** : synchroniser `lab.local` avec Entra ID (identité hybride).
- **Intune** : inscrire un poste Windows 11, stratégies de conformité, puis accès conditionnel « appareil conforme ».
- **SSPR** : réinitialisation du mot de passe en libre-service.
- **Exchange Online** : boîte partagée (Accès total / Envoyer en tant que), liste de distribution.
- Migrer les images vers **Windows Server 2025 / Windows 11 25H2** (les images 2022 / 24H2 utilisées sont annoncées obsolètes début 2027).
