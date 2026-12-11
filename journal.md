# Journal du labo — nuit du 10 au 11 décembre 2026

Matière brute pour les fiches incident et le README. Format : symptôme → cause → résolution.

## Mise en place

| Heure | Symptôme | Cause | Résolution |
|---|---|---|---|
| 20h55 | « Bad Request » sur account.live.com pendant l'inscription Azure | Page d'acceptation des conditions ouverte dans un onglet séparé, session perdue | Recharger l'onglet d'inscription, puis autre navigateur |
| 21h00 | Vérification du compte Microsoft refusée (« Cette méthode ne fonctionne pas ») | Trop de demandes de code en peu de temps | Changer de méthode de vérification, attendre |
| 21h05 | `az` : « Python 3.14 not found » | Dépendance Homebrew manquante | `brew install python@3.14` |
| 21h10 | Aucune taille de VM ni quota visibles | Fournisseurs de ressources `Microsoft.Compute` et `Microsoft.Network` non enregistrés sur l'abonnement neuf | `az provider register` |
| 21h12 | Toutes les tailles de VM « NotAvailableForSubscription » à Paris | Régions restreintes pour les comptes d'essai | Passage en Suède (swedencentral), taille B2s_v2 |
| 21h20 | Windows App refuse de s'installer | Exige macOS 15, le Mac est en 14.5 | Client RDP alternatif : Parallels Client |

## Active Directory

| Heure | Symptôme | Cause | Résolution |
|---|---|---|---|
| 21h36 | Rôle installé = AD CS au lieu d'AD DS | Noms de rôles proches (DS / CS / FS / LDS / RMS) | Retrait d'AD CS, installation d'AD DS |
| 21h54 | Session RDP coupée, code 0x4000001C | Redémarrage automatique de fin de promotion | Attendre, reconnexion en `LAB\labadmin` |
| 21h56 | Server Manager : 1 service arrêté (Clipboard User Service) | Service par utilisateur en démarrage différé, faux positif | Identifié, non critique, ignoré |
| 22h00 | PowerShell : `PositionalParameterNotFound`, puis `CommandNotFoundException` | Deux commandes sur une ligne ; `GET SERVICE` sans tiret | Une commande par ligne, syntaxe Verbe-Nom |
| 22h06 | « Windows cannot set the password… does not meet the password policy requirements » | Stratégie de mot de passe du domaine (longueur, complexité, nom interdit, historique) | Mot de passe conforme ; `Get-ADDefaultDomainPasswordPolicy` |
| 23h30 | Script : 4 comptes créés, crochat ignoré | Compte déjà créé à la main ; script idempotent | crochat à ajouter à GRP-Support à la main |
| 23h38 | Aucun verrouillage possible malgré les échecs | Seuil de verrouillage à 0 par défaut dans la Default Domain Policy | GPO : seuil 5, durée 10 min, `gpupdate /force` ; vérifié avec `Get-ADDefaultDomainPasswordPolicy` |
| 23h50 | amartin verrouillée après 6 mauvais mots de passe | Seuil de 5 atteint (`badPwdCount`) | Détecté avec `Search-ADAccount -LockedOut`, puis déverrouillage |
| 00h02 | Le texte « currently locked out » ne correspond plus à l'état réel | La fenêtre de propriétés d'ADUC ne se rafraîchit pas ; le verrouillage expire seul après 10 min | Fermer et rouvrir les propriétés avant d'agir ; déverrouillage via l'onglet Account |
| 00h06 | Origine du verrouillage à identifier | — | Observateur d'événements, journal Security, événement 4740, champ Caller Computer Name |
| 01h53 | Groupe GRP-Licence-M365 absent de la liste juste après sa création | Réplication entre services Microsoft (jusqu'à 5 min annoncées) | Attendre, ne pas recréer (doublon) |
| 01h57 | entra.microsoft.com : « Azure portal doesn't support your browser » | Safari de macOS 14.5 trop ancien pour le portail Azure/Entra | Google Chrome, fenêtre de navigation privée |
| 01h58 | Entra ouvert, mais compte affiché le compte personnel `@outlook…` | Session du compte perso dans Firefox → tenant créé avec l'abonnement Azure, pas le tenant M365 | Vérifier compte + tenant en haut à droite avant toute action |
| 02h00 | AADSTS50020 : « User account 'nassimbelouar@nassim716…' … does not exist in tenant 'Microsoft Services' … needs to be added as an external user » | L'URL de connexion contenait l'ID du tenant Azure (`xxxxxxxx-…`) : le compte nassim716 a été présenté au mauvais tenant | Fenêtre privée + `entra.microsoft.com/nassim716.onmicrosoft.com` (tenant forcé dans l'URL) |
| 02h10 | Licences Business Premium attribuées, mais aucun groupe dans la liste des licences (3 lignes « Utilisateur ») | Licence donnée directement à Sophie et Marc au lieu du groupe GRP-Licence-M365 | Affecter des licences → groupe GRP-Licence-M365, puis retrait des attributions directes de Sophie et Marc |
| 02h14 | Licence du groupe attribuée mais compteur bloqué à 1/25 : Sophie et Marc sans licence | Ajoutés comme **propriétaires** du groupe et non comme **membres** (« 2 propriétaires • 0 membres ») ; seuls les membres héritent de la licence | Ajout en membres ; propriétaires retirés (la gestion d'un groupe de licences revient à l'IT) |
| 02h43 | Première connexion de Sophie : « Installer Microsoft Authenticator » (mysignins.microsoft.com/register) | Inscription MFA demandée par Microsoft à la première connexion d'un compte | Enregistrement de l'application Authenticator sur le téléphone |
| 03h05 | Test du blocage : CA01 affichée « **Rapport seul** » dans la liste des stratégies | Stratégie créée sans passer l'état sur « Activé » : elle est évaluée mais ne bloque **rien** (d'où la connexion réussie de Sophie à 02h45) | Passage sur **Activé** ; vérifier systématiquement la colonne État après création |
| 03h08 | Scénario frontalier : France retirée de « Pays autorisés CH-FR » | Simuler une entreprise qui n'autorise que la Suisse | Outil **What If** (Sophie, France, navigateur) : CA01 → Bloquer l'accès, avant même un vrai test |
| 03h12 | 2 connexions admin en échec, code **50126** | Mot de passe mal saisi lors de la reconnexion au portail | Nouvelle saisie ; 50126 = identifiant ou mot de passe incorrect |
| 03h19 | Sophie : « Accès impossible pour le moment » | Connexion depuis la France, pays retiré de l'emplacement autorisé | Journal de connexion : Échec **53003**, onglet Accès conditionnel → CA01 Bloquer = Échec. France remise dans l'emplacement nommé |
| 00h06 | Gestes courants | — | Réinitialisation (bfavre, changement forcé), désactivation (ebonvin), ajout au groupe (crochat → GRP-Support) |
| 00h13 | « Windows cannot find 'sysdm.cp1' » | Chiffre 1 tapé au lieu de la lettre L (`.cpl` = module du Panneau de configuration) | `sysdm.cpl` |
| 00h20 | pc01 jointe au domaine | DNS du poste pointé vers le DC au préalable (`ipconfig /all`, `nslookup lab.local`) | Compte ordinateur `CN=pc01,CN=Computers,DC=lab,DC=local` créé, vérifié avec `Get-ADComputer` |
| 00h47 | Windows demande des identifiants pour lab.local en ajoutant GRP-Support | Session ouverte avec le compte local `pc01\labadmin`, qui ne peut pas lire l'annuaire | Saisir un compte du domaine |
| 00h50 | « The user name or password is incorrect » | `LAB/labadmin` tapé avec `/` au lieu de `\` | Format UPN `labadmin@lab.local` |
| 00h52 | GRP-Support ajouté aux utilisateurs du Bureau à distance de pc01 | Par défaut, seuls les administrateurs peuvent se connecter en RDP | sysdm.cpl → Remote → Select Users |
| 00h55 | Mot de passe initial de dmuller inconnu | Saisi masqué au lancement du script | Reset Password dans ADUC (en vrai : vérifier l'identité avant) |
| 00h58 | RDP refusé : « [0x1207] La connexion a été arrêtée, car votre mot de passe a expiré » | Case « User must change password at next logon » : avec NLA, le client RDP doit s'authentifier avant d'ouvrir la session et ne peut pas proposer le changement de mot de passe | Décocher la case pour ce test ; en vrai : 1re connexion sur le poste physique, portail SSPR, ou changement via Ctrl+Alt+Suppr dans une session déjà ouverte |
| 01h00 | `whoami/groups` introuvable, puis groupes affichés sans GRP-Support | Espace oublié ; session ouverte en `pc01\labadmin` (compte local, NTLM, niveau High) et pas en David | `whoami` d'abord ; connexion avec `dmuller@lab.local` → `lab\dmuller`, membre de `LAB\GRP-Support` |
| 01h03 | Session RDP coupée, code 0x0B08 | Windows 11 n'accepte qu'une session à distance à la fois : la nouvelle connexion a fermé l'autre | Normal sur un poste client ; plusieurs sessions = rôle Remote Desktop Services sur un serveur |
| 01h09 | Inscription essai M365 Business Premium : « Nous avons rencontré un problème », code 715-123280 | Blocage antifraude générique côté Microsoft (Firefox + VPN actif) | Nouvel essai dans Safari, fenêtre privée, sans VPN, adresse = celle de la carte ; « I am not a Tax registered entity » coché ; plan mensuel |
| 01h28 | Arrivée sur account.microsoft.com au lieu du centre d'admin | Session du compte personnel (MSA) déjà ouverte dans le navigateur | Fenêtre privée + admin.microsoft.com avec le compte pro @onmicrosoft.com |
| 01h43 | Identifiant de Sophie créé en `sophi.rey@…` | Faute de frappe à la création | Utilisateurs actifs → Sophie → « Gérer le nom d'utilisateur et l'adresse e-mail » → `sophie.rey` (l'ancienne adresse reste en alias) |

## Infos du labo

- Domaine `lab.local` (NetBIOS `LAB`), DC `dc01` 10.0.1.4, poste `pc01` 10.0.1.5
- Région Azure swedencentral, VM Standard_B2s_v2, arrêt auto 6h30
- Images Windows Server 2022 et Windows 11 24H2 marquées obsolètes au 1er février 2027 → passer à Server 2025 / Windows 11 25H2
- Tenant Microsoft 365 : `nassim716.onmicrosoft.com`, admin `nassimbelouar@nassim716.onmicrosoft.com` (essai Business Premium, plan mensuel, fin le 11/01/2027, facturation récurrente à désactiver)
