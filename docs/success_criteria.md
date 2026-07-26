Exemples :

### Statistique

* split figé avant optimisation ;
* absence de fuite de données connue ;
* baseline documentée ;
* ROC-AUC, PR-AUC, Brier et log-loss calculés ;
* calibration évaluée ;
* intervalles bootstrap ;
* seuil choisi sur validation uniquement ;
* test final utilisé une seule fois.

### LLM

* benchmark séparé du développement ;
* sorties JSON validées ;
* comparaison à une baseline déterministe ;
* négations et contradictions testées ;
* taux de fallback mesuré ;
* aucune influence sur la décision finale.

### Logiciel

* installation reproductible ;
* tests automatisés ;
* CI GitHub ;
* dépendances verrouillées ;
* image Docker ;
* exemples API exécutables.