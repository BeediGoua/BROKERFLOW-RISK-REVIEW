"""Télécharge le dataset crédit UCI pour BrokerFlow.

Source : UCI Machine Learning Repository, via le package ``ucimlrepo``.
Dataset : Default of Credit Card Clients (id=350)
  - ~30 000 observations
  - 23 variables prédictives (historique de paiement, montants, etc.)
  - 1 cible : défaut de paiement le mois suivant
  - licence CC BY 4.0
  - page : https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients

``ucimlrepo`` est le client Python officiel pour importer ces datasets
sans télécharger/parser un CSV à la main. On récupère notamment :
  - dataset.data.features  → variables X
  - dataset.data.targets   → variable y

Sortie locale (non versionnée) :
  data/raw/uci_credit/features.parquet
  data/raw/uci_credit/target.parquet
"""

from pathlib import Path

import pandas as pd
from ucimlrepo import fetch_ucirepo

OUTPUT_DIR = Path("data/raw/uci_credit")
UCI_DATASET_ID = 350  # Default of Credit Card Clients


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    dataset = fetch_ucirepo(id=UCI_DATASET_ID)
    features = dataset.data.features.copy()
    target = dataset.data.targets.copy()

    features.to_parquet(OUTPUT_DIR / "features.parquet", index=False)
    target.to_parquet(OUTPUT_DIR / "target.parquet", index=False)

    print(f"Dataset: {dataset.metadata.get('name', UCI_DATASET_ID)}")
    print(f"Features shape: {features.shape}")
    print(f"Target shape: {target.shape}")


if __name__ == "__main__":
    main()
