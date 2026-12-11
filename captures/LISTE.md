# Captures

Règle : aucune capture ne montre le terminal de travail, un onglet personnel, un mot de passe ou un QR code MFA.
Originaux non recadrés : `_brut/` (non publié). Captures sensibles : `_prive/` (non publié).

| Fichier | Contenu | État |
|---|---|---|
| 05-pc01-dns-ipconfig-nslookup.png | pc01 : DNS = 10.0.1.4, `nslookup lab.local` OK | ✅ recadrée |
| 07-aduc-pc01-dans-computers.png | ADUC : pc01 dans le conteneur Computers | ✅ |
| 09-m365-licence-par-groupe-3-25.png | 3/25 licences, ligne GRP-Licence-M365 type Groupe | ✅ recadrée (onglets retirés) |
| 10-sophie-connexion-france-ok.png | Sophie connectée depuis la France (myapps) | ✅ popup floutée |

Les preuves AD (domaine, comptes, verrouillage, 4740, jonction de pc01) sont en **texte réel** dans `../preuves/`, plus fiables qu'une capture.

## À refaire plus tard (VM rallumées, terminal hors champ)

- ADUC : déverrouillage du compte (onglet Account) et réinitialisation du mot de passe
- Observateur d'événements : événement 4740 ouvert
- RDP 0x1207 (mot de passe à changer + NLA)
- Entra : stratégie CA01 activée, emplacement nommé CH-FR
- Entra : journal de connexion bloqué (AADSTS53003) avec le scénario frontalier
