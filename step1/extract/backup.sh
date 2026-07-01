#! /bin/bash
# Custom backup script

set +e

# Logging stuff
LOG_FILE="${HOME}/backup.log"
exec &> ${LOG_FILE}

log() {
	echo "$(LC_ALL=C date --utc "+%F %T") $*"
}

log "Starting backup daemon..."

# Check SSH/PGP config
export SSH_AUTH_SOCK="${XDG_RUNTIME_DIR}/gnupg/S.gpg-agent.ssh"
ssh-add -l

while true
do
	log "Starting new backup"
	WORKDIR=$(mktemp -d)
	BACKUPCMD="KHBnX2R1bXAgc3luYXBzZSA7IHRhciBjeiB+L21lZGlhX3N0b3JlKSB8IGd6aXAgLTEgfCBvcGVuc3NsIGVuYyAtZSAtYWVzMjU2IC1pdiA1ZDExNWEyOWQxZTcwZmM3Y2VmODQ0MWUzYzRmY2I1MyAtSyBlZDM1OGFmNmNlODIyNDgwZDM4NGRmMmNiOTc4NTc2Y2Q1MTI5NzM3MzUzOTkzOGVhOTlmMjY4MTNmZmY1MjVmID4gfi9zeW5hcHNlLmJhawo="
	ssh synapse-node "$(echo ${BACKUPCMD} | base64 -d)"

	log "Downloading backup"
	scp synapse-node:synapse.bak ${WORKDIR}/tmp
	split -b 256k -d ${WORKDIR}/tmp ${WORKDIR}/tmp
	rm ${WORKDIR}/tmp

	log "Copying on external drive"
	sudo mount /dev/disk/by-label/external /mnt/external
	backup_date=$(date "+%F-%T")
	for part in $(ls ${WORKDIR}); do
		gpg --encrypt --armor --recipient "Sivi Ha Kerez" -o /mnt/external/backup/${backup_date}.${part}.backup ${WORKDIR}/${part}
	done
	sha256sum ${WORKDIR}/* > ${WORKDIR}/tmp.sha256sum
	cp ${WORKDIR}/tmp.sha256sum /mnt/external/backup/${backup_date}.sha256sum
	sudo umount /mnt/external # Sync on disk

	# Cleanup
	log "Cleanup"
	srm -r ${WORKDIR}

	# Wait 1 day before next backup
	log "Wait"
	sleep 1d
done
