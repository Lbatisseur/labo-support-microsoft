# Fiche 06 — Microsoft 365 : la licence par groupe ne s'applique pas

| | |
|---|---|
| **Priorité** | P3 : des utilisateurs sans Outlook ni Teams |
| **Périmètre** | Microsoft 365, Entra ID (licences par groupe, incluses dans Entra ID P1) |
| **Temps de résolution** | 15 min |

## Objectif

Attribuer la licence **Microsoft 365 Business Premium** par un groupe de sécurité (`GRP-Licence-M365`) : un utilisateur reçoit la licence en entrant dans le groupe et la perd en sortant. Arrivées et départs se gèrent alors en un seul geste.

## Trois erreurs rencontrées, dans l'ordre

| Symptôme | Cause | Correction |
|---|---|---|
| Page Licences : 3 lignes de type **Utilisateur**, aucune ligne **Groupe** | Licence donnée **directement** à Sophie et Marc au lieu du groupe | *Affecter des licences* → groupe `GRP-Licence-M365` |
| Après retrait des licences directes : compteur bloqué à **1/25** | Le groupe affichait **« 2 propriétaires • 0 membres »** : Sophie et Marc étaient **propriétaires**, pas **membres** | Ajout en **membres** ; retrait des propriétaires |
| Groupe absent de la liste juste après sa création | **Réplication** entre services Microsoft (jusqu'à 5 minutes annoncées) | Attendre, ne pas recréer (risque de doublon) |

| Propriétaire | Membre |
|---|---|
| Gère le groupe | Fait partie du groupe |
| **Ne reçoit pas** la licence | **Reçoit** la licence et les droits |

## Résultat

Licences Business Premium : **3/25**, avec une ligne **GRP-Licence-M365, type Groupe** (`captures/09-m365-licence-par-groupe-3-25.png`).

## Bonnes pratiques

- **Ordre de migration** d'une licence directe vers une licence par groupe : 1) ajouter l'utilisateur au groupe, 2) vérifier que la licence héritée est active, 3) **seulement ensuite** retirer la licence directe. Dans l'ordre inverse, l'utilisateur perd Outlook et Teams pendant quelques minutes.
- **Audit de licences** : rechercher les attributions **directes** restantes. Ce sont elles qui survivent aux départs et coûtent de l'argent.
- **Type de groupe** : un groupe de **sécurité** pour les droits et les licences ; un groupe **Microsoft 365** pour collaborer (Teams, SharePoint, boîte mail).
- Pour aller plus loin : groupe **dynamique** (règle du type `user.department -eq "Support"`), qui ajoute et retire les membres automatiquement.
