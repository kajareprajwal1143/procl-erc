#!/bin/bash
# NOTE: the USC SAIL credential that upstream hard-coded here has been removed.
# IEMOCAP is licensed individually; supply your own in the environment:
#   export IEMOCAP_USER=...  IEMOCAP_PASSWORD=...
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
module load openssl
module load ca-certificates-mozilla

# export PATH=<HPC_ROOT>/bin/aria2/bin:$PATH
export LD_LIBRARY_PATH=<OPENSSL_PREFIX>:$LD_LIBRARY_PATH
export PATH=<HPC_ROOT>/aria2-local/bin:$PATH

aria2c -x 16 -s 16 --continue=true --check-certificate=false --dir="<HPC_ROOT>/dataset/" --http-user="$IEMOCAP_USER" --http-passwd="$IEMOCAP_PASSWORD" https://sail.usc.edu/databases/iemocap/IEMOCAP_full_release.tar.gz
