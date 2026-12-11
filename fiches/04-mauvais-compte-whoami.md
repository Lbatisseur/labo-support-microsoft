# Fiche 04 — « Je n'ai pas accès » : vérifier avec quel compte on est connecté

| | |
|---|---|
| **Priorité** | P4 : demande simple, résolue au premier appel |
| **Périmètre** | Windows, Active Directory, Microsoft 365 |
| **Temps de résolution** | 2 min |

## Symptôme

Un utilisateur dit ne pas avoir accès à une ressource alors qu'il est bien dans le bon groupe.

Dans le labo : la commande `whoami /groups` n'affichait pas `GRP-Support` pour « David ».

## Diagnostic

```
whoami
whoami /groups
```

Le résultat montrait :

- `NT AUTHORITY\Local account and member of Administrators group` → **compte local**, pas un compte du domaine ;
- `NTLM Authentication` → pas d'authentification Kerberos, donc pas le domaine ;
- `Mandatory Label\High Mandatory Level` → session administrateur.

La session était celle de **`pc01\labadmin`**, et non celle de `lab\dmuller`.

## Cause

L'utilisateur n'est pas connecté avec le compte qu'il croit.

## Résolution

- Se reconnecter avec le bon compte (`dmuller@lab.local`), puis relancer `whoami`.
- Si l'utilisateur vient d'être **ajouté à un groupe** : les groupes sont chargés à l'ouverture de session. Il doit se **déconnecter et se reconnecter**.

## Le même piège côté Microsoft 365

Un navigateur déjà connecté à un **compte Microsoft personnel** (Outlook.com, OneDrive perso) envoie sur `account.microsoft.com` au lieu du centre d'administration de l'entreprise.

| Compte personnel (MSA) | Compte professionnel (Entra ID) |
|---|---|
| `@outlook.fr`, `@hotmail.com`… | `@entreprise.onmicrosoft.com` ou domaine de l'entreprise |
| Géré par l'utilisateur | Géré par l'administrateur de l'entreprise |

Résolution : fenêtre privée, ou profil de navigateur séparé, et connexion avec le compte professionnel.

## Prévention

- Réflexe support : **`whoami` en premier**, avant de toucher aux droits.
- Un profil de navigateur par compte (personnel / professionnel).
