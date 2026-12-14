# System 1 Stress Test

## Controlled Perturbation

The claim amount was changed while all other inputs remained the same.

### Command

```bash
python -c "from system_1.router import route_document; base={'document_id':'STRESS001','status':'validated','document':{'claim_amount':100000}}; changed={'document_id':'STRESS001','status':'validated','document':{'claim_amount':100001}}; print('Original:', route_document(base)); print('Perturbed:', route_document(changed))"
