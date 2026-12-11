#!/usr/bin/env bash
# Labo support Microsoft : 1 contrôleur de domaine + 1 poste Windows 11 dans Azure.
#
# Usage :
#   ./deploy-lab.sh deploy   crée le réseau et les 2 VM (environ 10 min)
#   ./deploy-lab.sh dns      fait pointer le DNS du poste vers le DC (après la promotion AD)
#   ./deploy-lab.sh ips      affiche les IP publiques pour se connecter en RDP
#   ./deploy-lab.sh stop     arrête et désalloue les VM (plus de facturation de calcul)
#   ./deploy-lab.sh start    redémarre les VM
#   ./deploy-lab.sh delete   supprime tout le labo
set -euo pipefail

RG="rg-lab-support"
LOCATION="swedencentral"   # Paris et Suisse fermées aux comptes gratuits
VNET="vnet-lab"
SUBNET="snet-lab"
NSG="nsg-lab"
DC="dc01"
DC_IP="10.0.1.4"         # IP privée fixe du contrôleur de domaine
CLIENT="pc01"
SIZE="Standard_B2s_v2"   # 2 vCPU, 8 Go : 2 VM = 4 vCPU, la limite d'un compte gratuit
ADMIN_USER="labadmin"
SHUTDOWN_UTC="0530"      # arrêt automatique à 6h30 heure de Paris, au cas où

IMG_SERVER="Win2022Datacenter"
IMG_CLIENT="MicrosoftWindowsDesktop:windows-11:win11-24h2-pro:latest"

deploy() {
  # Mot de passe : variable ADMIN_PW, sinon fichier .lab-password, sinon saisie au clavier
  if [[ -z "${ADMIN_PW:-}" && -f "$(dirname "$0")/.lab-password" ]]; then
    ADMIN_PW=$(cat "$(dirname "$0")/.lab-password")
  fi
  if [[ -z "${ADMIN_PW:-}" ]]; then
    read -rsp "Mot de passe admin des VM (12 caractères min., maj., min., chiffre, symbole) : " ADMIN_PW; echo
  fi
  MY_IP=$(curl -s https://api.ipify.org)
  echo "Ton IP publique : $MY_IP (seule autorisée en RDP)"

  az group create -n "$RG" -l "$LOCATION" -o none

  # Réseau : un VNet, un sous-réseau, un pare-feu (NSG) qui n'ouvre le RDP qu'à ton IP
  az network nsg create -g "$RG" -n "$NSG" -o none
  az network nsg rule create -g "$RG" --nsg-name "$NSG" -n allow-rdp-from-me \
    --priority 100 --access Allow --protocol Tcp --direction Inbound \
    --source-address-prefixes "$MY_IP" --destination-port-ranges 3389 -o none
  az network vnet create -g "$RG" -n "$VNET" --address-prefix 10.0.0.0/16 \
    --subnet-name "$SUBNET" --subnet-prefix 10.0.1.0/24 --network-security-group "$NSG" -o none

  echo "Création de $DC (Windows Server 2022)..."
  az vm create -g "$RG" -n "$DC" --image "$IMG_SERVER" --size "$SIZE" \
    --vnet-name "$VNET" --subnet "$SUBNET" --nsg "" --private-ip-address "$DC_IP" \
    --public-ip-sku Standard --storage-sku StandardSSD_LRS \
    --admin-username "$ADMIN_USER" --admin-password "$ADMIN_PW" -o none

  echo "Création de $CLIENT (Windows 11)..."
  az vm create -g "$RG" -n "$CLIENT" --image "$IMG_CLIENT" --size "$SIZE" \
    --vnet-name "$VNET" --subnet "$SUBNET" --nsg "" \
    --public-ip-sku Standard --storage-sku StandardSSD_LRS \
    --admin-username "$ADMIN_USER" --admin-password "$ADMIN_PW" -o none

  for vm in "$DC" "$CLIENT"; do
    az vm auto-shutdown -g "$RG" -n "$vm" --time "$SHUTDOWN_UTC" -o none
  done

  ips
  echo "Connexion : Windows App > Ajouter un PC > IP publique, utilisateur $ADMIN_USER"
}

dns() {
  # Dans Azure, on ne fixe pas le DNS dans Windows : on le règle sur la carte réseau de la VM.
  NIC_ID=$(az vm show -g "$RG" -n "$CLIENT" --query "networkProfile.networkInterfaces[0].id" -o tsv)
  az network nic update --ids "$NIC_ID" --dns-servers "$DC_IP" -o none
  az vm restart -g "$RG" -n "$CLIENT" -o none
  echo "$CLIENT utilise maintenant $DC_IP comme DNS (VM redémarrée)."
}

ips()    { az vm list-ip-addresses -g "$RG" -o table; }
stop()   { az vm deallocate -g "$RG" -n "$DC" --no-wait; az vm deallocate -g "$RG" -n "$CLIENT" --no-wait; echo "Arrêt demandé."; }
start()  { az vm start -g "$RG" -n "$DC" -o none; az vm start -g "$RG" -n "$CLIENT" -o none; ips; }
delete() { az group delete -n "$RG" --yes --no-wait; echo "Suppression du labo lancée."; }

case "${1:-}" in
  deploy|dns|ips|stop|start|delete) "$1" ;;
  *) sed -n '2,11p' "$0"; exit 1 ;;
esac
