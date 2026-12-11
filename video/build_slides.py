import html, os, re
CAP = "../../captures/"
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1920px;height:1080px;font-family:-apple-system,'Helvetica Neue',Helvetica,sans-serif;background:#0f1b2d;color:#eef2f7;overflow:hidden;position:relative}
.top{position:absolute;top:0;left:0;right:0;height:10px;background:linear-gradient(90deg,#0078d4,#50e6ff)}
.wrap{padding:70px 90px 0 90px}
.kicker{font-size:30px;letter-spacing:3px;text-transform:uppercase;color:#50e6ff;font-weight:600}
h1{font-size:68px;line-height:1.1;margin-top:14px;font-weight:700}
h2{font-size:56px;margin-top:10px;font-weight:700}
.sub{font-size:34px;color:#b9c6d8;margin-top:22px;line-height:1.4}
.cols{display:flex;gap:50px;margin-top:40px;align-items:flex-start}
.col{flex:1}
ul{list-style:none;margin-top:10px}
li{font-size:34px;line-height:1.35;margin:16px 0;padding-left:44px;position:relative}
li:before{content:'';position:absolute;left:6px;top:16px;width:16px;height:16px;border-radius:4px;background:#0078d4}
li.ok:before{background:#3fb950}
li.ko:before{background:#f85149}
b{color:#fff}
.term{background:#05070b;border:2px solid #2b3a52;border-radius:14px;padding:26px 30px;font-family:'SF Mono',Menlo,monospace;font-size:27px;line-height:1.38;color:#d7e1ee;white-space:pre}
.term .hl{color:#ffd166;font-weight:700}
.term .g{color:#3fb950}
.term .r{color:#f85149}
.shot{border-radius:14px;border:2px solid #2b3a52;max-width:100%;max-height:820px;display:block}
.foot{position:absolute;bottom:34px;left:90px;right:90px;display:flex;justify-content:space-between;font-size:24px;color:#7f90a8}
.tag{display:inline-block;background:#13314f;color:#9fd8ff;border:1px solid #1f5a8a;border-radius:999px;padding:8px 22px;font-size:26px;margin:8px 10px 0 0}
.box{background:#13233a;border:2px solid #2b3a52;border-radius:16px;padding:26px 30px;font-size:30px;line-height:1.4}
table{border-collapse:collapse;font-size:29px;width:100%}
td{padding:12px 16px;border-bottom:1px solid #2b3a52;vertical-align:top}
td:first-child{color:#9fb3cc;width:34%}
.arch{display:flex;gap:40px;margin-top:50px}
.zone{flex:1;border:2px dashed #3a5478;border-radius:20px;padding:30px}
.zone h3{font-size:32px;color:#50e6ff;margin-bottom:20px}
.node{background:#13233a;border:2px solid #0078d4;border-radius:14px;padding:20px 24px;font-size:29px;margin:16px 0;line-height:1.35}
.node small{color:#9fb3cc;font-size:25px}
.shotwrap{position:relative;display:inline-block}
.hlbox{position:absolute;border:6px solid #ffd166;border-radius:10px;box-shadow:0 0 0 4px rgba(0,0,0,.35),0 0 34px rgba(255,209,102,.7)}
.lbl{position:absolute;background:#ffd166;color:#0f1b2d;font-weight:700;font-size:27px;padding:8px 18px;border-radius:10px;white-space:nowrap;box-shadow:0 6px 20px rgba(0,0,0,.45)}
"""
def page(num, kicker, body, total=13):
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="top"></div><div class="wrap"><div class="kicker">{kicker}</div>{body}</div>
<div class="foot"><span>Labo support Microsoft — AD + Microsoft 365 / Entra ID</span><span>{num:02d} / {total:02d}</span></div></body></html>"""
def T(s): return html.escape(s)
def shot(img, maxh, marks):
    out = f'<div class="shotwrap"><img class="shot" style="max-height:{maxh}px" src="{CAP}{img}">'
    for m in marks:
        (x,y,w,h,label,lx,ly), st = m[:7], (m[7] if len(m) > 7 else 2)
        out += f'<div class="hlbox" data-s="{st}" style="left:{x}%;top:{y}%;width:{w}%;height:{h}%"></div>'
        out += f'<div class="lbl" data-s="{st}" style="left:{lx}%;top:{ly}%">{label}</div>'
    return out + '</div>' 

slides = []
slides.append(page(1,"Démo technique",
"""<h1 style="font-size:92px;margin-top:150px">Labo support Microsoft</h1>
<div class="sub" style="font-size:44px">Active Directory · poste Windows 11 · Microsoft 365 · Entra ID</div>
<div style="margin-top:60px"><span class="tag">40 incidents réels notés</span><span class="tag">8 fiches incident</span><span class="tag">scripts PowerShell & az CLI</span></div>
<div class="sub" style="margin-top:80px">Nassim Belouar — monté en une nuit, 10 → 11 décembre 2026</div>"""))

slides.append(page(2,"Architecture",
"""<h2>Sur site simulé dans Azure + cloud Microsoft 365</h2>
<div class="arch">
 <div class="zone"><h3>Azure — créé par script (az CLI)</h3>
  <div class="node"><b>dc01</b> — Windows Server 2022<br><small>AD DS + DNS · domaine lab.local · 10.0.1.4</small></div>
  <div class="node"><b>pc01</b> — Windows 11 Pro<br><small>joint au domaine · DNS → 10.0.1.4</small></div>
  <div class="node"><b>NSG</b><br><small>RDP autorisé depuis une seule adresse IP</small></div></div>
 <div class="zone"><h3>Microsoft 365 Business Premium</h3>
  <div class="node"><b>Entra ID</b><br><small>utilisateurs cloud · groupe GRP-Licence-M365</small></div>
  <div class="node"><b>Licences par groupe</b><br><small>Business Premium attribuée via le groupe</small></div>
  <div class="node"><b>Accès conditionnel</b><br><small>CA01 : bloquer hors Suisse / France · MFA</small></div></div>
</div>"""))

term3 = T("""PS> Get-ADDomain
DNSRoot      : lab.local
NetBIOSName  : LAB
PDCEmulator  : dc01.lab.local

PS> Get-Service NTDS, DNS, Netlogon, Kdc
DNS       Running   DNS Server
Kdc       Running   Kerberos Key Distribution Center
Netlogon  Running   Netlogon
NTDS      Running   Active Directory Domain Services""")
slides.append(page(3,"Active Directory",
f"""<h2>Domaine lab.local, OU par service, comptes créés par script</h2>
<div class="cols"><div class="col"><div class="term">{term3}</div></div>
<div class="col"><ul>
<li>OU <b>Commercial</b> et <b>SUPPORT</b>, groupes <b>GRP-*</b></li>
<li>Utilisateurs créés depuis un <b>CSV</b> par <b>New-LabUsers.ps1</b> (idempotent)</li>
<li>Gestes support : réinitialisation, désactivation, ajout à un groupe</li>
<li>Stratégie de mot de passe : 7 car., complexité, historique 24</li></ul></div></div>"""))

term4 = """<span class="hl">PS&gt; .\\verrouiller.ps1</span>   # 6 mauvais mots de passe (seuil GPO = 5)

<span data-s="2">PS&gt; Search-ADAccount -LockedOut
Name          SamAccountName  LockedOut
Alice Martin  amartin         <span class="r">True</span></span>

<span data-s="3"><span class="hl">Événement 4740</span> (journal Security)
Compte verrouillé    : amartin
Caller Computer Name : <span class="hl">dc01</span></span>

<span data-s="4">PS&gt; Unlock-ADAccount amartin
LockedOut : <span class="g">False</span></span>"""
slides.append(page(4,"Incident 1 — compte verrouillé",
f"""<h2>« Mon mot de passe ne marche plus »</h2>
<div class="cols"><div class="col" style="flex:1.25"><div class="term">{term4}</div></div>
<div class="col"><ul>
<li><b>1.</b> Vérifier l'identité de l'appelant</li>
<li data-s="2"><b>2.</b> Confirmer le verrouillage</li>
<li data-s="3"><b>3.</b> Trouver la <b>machine d'origine</b> : événement 4740</li>
<li data-s="4"><b>4.</b> Déverrouiller, puis traiter la cause (mot de passe enregistré sur un téléphone…)</li></ul>
<div class="box" data-s="4" style="margin-top:30px;font-size:27px">GPO Default Domain Policy : seuil <b>5</b>, durée <b>10 min</b> (0 par défaut = aucune protection)</div></div></div>"""))

slides.append(page(5,"Poste client",
f"""<h2>pc01 rejoint le domaine : le DNS d'abord</h2>
<div class="cols"><div class="col" style="flex:1.3">{shot("05-pc01-dns-ipconfig-nslookup.png",780,[(2.5,69.6,48,3.8,"DNS = le contrôleur de domaine",52,69.2),(0.5,75.2,45,13.8,"lab.local → 10.0.1.4",47,79.5)])}</div>
<div class="col"><ul>
<li>DNS du poste = <b>contrôleur de domaine</b> (10.0.1.4)</li>
<li><b>nslookup lab.local</b> répond avant la jonction</li>
<li><b>Test-ComputerSecureChannel</b> : <span style="color:#3fb950">True</span></li>
<li>Bureau à distance autorisé <b>par groupe</b> (LAB\\GRP-Support)</li></ul></div></div>"""))

slides.append(page(6,"Poste client",
f"""<h2>Le compte ordinateur arrive dans « Computers »</h2>
<div class="cols"><div class="col" style="flex:1.3">{shot("07-aduc-pc01-dans-computers.png",780,[(32.2,25.2,38.2,3.7,"Compte ordinateur pc01",38,30.5),(14.2,33.5,10.7,3.7,"Conteneur « Computers »",3,38.8)])}</div>
<div class="col"><ul>
<li>CN=pc01,CN=<b>Computers</b>,DC=lab,DC=local</li>
<li>« Computers » est un <b>conteneur</b>, pas une OU : aucune GPO ne peut y être liée</li>
<li>Bonne pratique : déplacer le poste dans une <b>OU</b> dédiée</li></ul></div></div>"""))

slides.append(page(7,"Incident 2 — Bureau à distance",
"""<h2>« [0x1207] … votre mot de passe a expiré »</h2>
<div class="cols"><div class="col"><div class="box">
<b>Symptôme</b> : nouvel arrivant, mot de passe tout juste créé, connexion RDP refusée.<br><br>
<b>Cause</b> : « changer le mot de passe à la prochaine ouverture de session » = mot de passe expiré d'office. Avec <b>NLA</b>, l'authentification a lieu <b>avant</b> l'ouverture de session : aucun écran pour le changer.</div></div>
<div class="col"><ul>
<li>Diagnostic : onglet <b>Account</b> dans ADUC</li>
<li>Solutions : 1re connexion sur site, <b>SSPR</b>, Ctrl+Alt+Suppr dans une session ouverte</li>
<li>Puis <b>whoami</b> : vérifier qu'on est bien le bon compte (piège : session locale <b>pc01\\labadmin</b>)</li></ul></div></div>"""))

slides.append(page(8,"Microsoft 365",
f"""<h2>Licence attribuée par groupe : 3 erreurs corrigées</h2>
<div class="cols"><div class="col" style="flex:1.2">{shot("09-m365-licence-par-groupe-3-25.png",760,[(9,23,26,5.6,"3 licences attribuées sur 25",37,24.2),(21.5,88,53,5.4,"Attribuée par le GROUPE",44,80.8)])}</div>
<div class="col"><ul>
<li class="ko">Licence donnée <b>en direct</b> aux utilisateurs</li>
<li class="ko">Utilisateurs ajoutés comme <b>propriétaires</b>, pas <b>membres</b> → 1/25</li>
<li class="ko">Groupe « introuvable » : <b>réplication</b>, ne pas recréer</li>
<li class="ok">Résultat : <b>3/25</b>, ligne <b>Groupe</b> → un départ = retrait du groupe</li></ul></div></div>"""))

slides.append(page(9,"Entra ID — accès conditionnel",
f"""<h2>CA01 : bloquer les connexions hors Suisse / France</h2>
<div class="cols"><div class="col"><table>
<tr><td>Utilisateurs</td><td>Sophie, Marc — <b>admin exclu (break-glass)</b></td></tr>
<tr><td>Ressources</td><td>Toutes</td></tr>
<tr><td>Réseau</td><td>Tout emplacement <b>sauf</b> « Pays autorisés CH-FR »</td></tr>
<tr><td>Accorder</td><td><span style="color:#f85149"><b>Bloquer l'accès</b></span></td></tr>
<tr><td>Prérequis</td><td>Paramètres de sécurité par défaut désactivés</td></tr></table>
<div class="box" style="margin-top:26px;font-size:26px">Piège évité : inclure les emplacements « <b>approuvés</b> » = la règle ne s'applique à <b>rien</b>.<br>En production : « <b>Rapport uniquement</b> » d'abord.</div></div>
<div class="col">{shot("10-sophie-connexion-france-ok.png",640,[(94,15.3,5.8,5.8,"Sophie Rey connectée",66,22.5),(16.5,6,21,4.4,"Portail utilisateur",16,11.5)])}
<div class="sub" style="font-size:27px;margin-top:14px">Sophie depuis la France, après inscription MFA (Authenticator) : <span style="color:#3fb950"><b>accès autorisé</b></span></div></div></div>"""))

slides.append(page(10,"Incident 3 — accès conditionnel",
f"""<h2>« Je ne peux plus me connecter » : la frontalière</h2>
<div class="cols" style="margin-top:30px"><div class="col" style="flex:1.15">{shot("11-sophie-bloquee-acces-conditionnel.png",640,[(38.5,30.8,40.5,12.5,"Bloquée par CA01",1,34)])}</div>
<div class="col"><ul style="margin-top:0">
<li style="font-size:30px;margin:8px 0"><b>Scénario</b> : l'entreprise n'autorise plus que la Suisse ; Sophie se connecte depuis la France</li>
<li data-s="2" style="font-size:30px;margin:8px 0"><b>What If</b> : Sophie + France → <b>CA01 · Bloquer l'accès</b></li></ul>
<div data-s="2" style="margin:12px 0 0 0">{shot("12-whatif-ca01-bloquer.png",230,[(0.3,74,99,24,"Résultat What If",68,3)])}</div>
<div class="box" data-s="3" style="margin-top:18px;font-size:25px;padding:18px 24px">
<b>Piège trouvé</b> : CA01 était en « <b>Rapport seul</b> » : elle ne bloquait <b>rien</b>. Toujours vérifier l'<b>État</b>.<br>
<b>Correction</b> : France ajoutée après validation de la sécurité → accès rétabli.</div></div></div>"""))

slides.append(page(11,"Incident 3 — diagnostic",
f"""<h2>Le journal de connexion donne la cause en 2 minutes</h2>
<div class="cols" style="margin-top:28px"><div class="col" style="flex:1.45">
<div>{shot("13-journal-connexion-sophie-53003.png",150,[(0.3,24.5,99.4,26,"Échec · 53003",62,70,1)])}</div>
<div data-s="2" style="margin-top:16px">{shot("14-journal-details-raison.png",185,[(0.3,46,99.4,52,"Raison de l'échec",70,4)])}</div>
<div data-s="3" style="margin-top:16px">{shot("15-journal-onglet-acces-conditionnel.png",235,[(0.3,32.5,99.4,17.5,"CA01 · Bloquer · Échec",52,78,3)])}</div></div>
<div class="col"><ul style="margin-top:0">
<li style="font-size:30px;margin:10px 0"><b>1.</b> Entra → <b>Journaux de connexion</b> → filtrer sur Sophie : <b>Échec, 53003</b></li>
<li data-s="2" style="font-size:30px;margin:10px 0"><b>2.</b> Raison : <b>bloquée par l'accès conditionnel</b></li>
<li data-s="3" style="font-size:30px;margin:10px 0"><b>3.</b> Onglet <b>Accès conditionnel</b> : c'est <b>CA01</b> qui bloque</li></ul>
<div class="box" data-s="3" style="margin-top:20px;font-size:25px;padding:18px 24px">L'onglet <b>Emplacement</b> montre le pays vu par Microsoft : un <b>VPN</b> peut le changer.</div></div></div>"""))

slides.append(page(12,"Méthode",
"""<h2>Chaque problème devient une fiche</h2>
<div class="cols"><div class="col"><ul>
<li><b>Journal</b> tenu en direct : heure, symptôme, cause, résolution (40 entrées)</li>
<li><b>8 fiches</b> : symptôme → diagnostic → cause → résolution → prévention</li>
<li>Codes d'erreur expliqués : <b>0x1207</b>, <b>0x0B08</b>, <b>4740</b>, <b>AADSTS50020</b>, <b>AADSTS53003</b></li>
<li>Réflexes : <b>identité</b> avant reset, <b>whoami</b>, bon <b>tenant</b>, <b>moindre privilège</b></li></ul></div>
<div class="col"><div class="box">
<b>Prochaines étapes</b><br>• Entra Connect (identité hybride)<br>• Intune + appareil conforme<br>• SSPR<br>• Exchange Online : boîte partagée</div></div></div>"""))

slides.append(page(13,"Merci",
"""<h1 style="font-size:84px;margin-top:170px">Le dépôt complet</h1>
<div class="sub" style="font-size:40px">Scripts, preuves PowerShell, 8 fiches incident, journal</div>
<div class="sub" style="font-size:44px;color:#50e6ff;margin-top:40px">github.com/Lbatisseur/labo-support-microsoft</div>
<div class="sub" style="margin-top:90px;font-size:38px">Disponible pour une démo en visio de 15 minutes</div>"""))

os.makedirs("slides", exist_ok=True)
for i, s in enumerate(slides, 1):
    steps = max([1] + [int(n) for n in re.findall(r'data-s="(\d+)"', s)])
    for k in range(1, steps+1):
        hide = "".join(f'[data-s="{j}"]{{visibility:hidden}}' for j in range(k+1, steps+1))
        open(f"slides/s{i:02d}_{k}.html","w",encoding="utf-8").write(s.replace("</style>", hide + "</style>"))
print(len(slides), "slides")
