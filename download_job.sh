#!/bin/bash
#SBATCH --job-name=download_iemocap
#SBATCH --output=<HPC_ROOT>/PRC-Emo/logs/%x_%j.out
#SBATCH --error=<HPC_ROOT>/PRC-Emo/logs/%x_%j.err
#SBATCH --partition=fat
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=2-00:00:00
#SBATCH -D <HPC_ROOT>/PRC-Emo

# Create logs directory
mkdir -p logs

module purge
module load gcc
# IEMOCAP is licensed individually by USC SAIL. Put the credentials THEY issue you
# in the environment before running this; they are deliberately not stored here:
#   export IEMOCAP_USER=...  IEMOCAP_PASSWORD=...
: "${IEMOCAP_USER:?set IEMOCAP_USER to your own USC SAIL credential}"
: "${IEMOCAP_PASSWORD:?set IEMOCAP_PASSWORD to your own USC SAIL credential}"

module load openssl
module load ca-certificates-mozilla

# export PATH=<HPC_ROOT>/bin/aria2/bin:$PATH
# Point this at your own OpenSSL if `module load openssl` is not enough.
# export LD_LIBRARY_PATH=<OPENSSL_PREFIX>/lib64:$LD_LIBRARY_PATH
export PATH=<HPC_ROOT>/aria2-local/bin:$PATH

aria2c -x 16 -s 16 --continue=true --check-certificate=false --dir="<HPC_ROOT>/dataset/" --http-user="$IEMOCAP_USER" --http-passwd="$IEMOCAP_PASSWORD" https://sail.usc.edu/databases/iemocap/IEMOCAP_full_release.tar.gz
