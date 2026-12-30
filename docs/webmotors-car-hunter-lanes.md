# Lanes do Car Hunter (catálogo sintético)

Este catálogo público contém só lanes de busca de **exemplo**. Não inclui perfil pessoal de compra, lista de vendedores nem configuração viva de hunt.

A fonte executável é o bloco `car-hunter-lanes` abaixo. Sincronize com:

```bash
python scripts/sync_lanes_from_doc.py
```

Lanes específicas do operador ficam em arquivo local e entram com `--lanes-file`. Não faça commit de orçamento pessoal, contato de vendedor ou IDs de anúncio capturados.

Notas técnicas de filtro: [webmotors-api-filtros.md](webmotors-api-filtros.md)

## Regras de exemplo

- Geografia deste demo: São Paulo
- Câmbio: automático
- Uma lane demo habilitada

## Apêndice — definição executável das lanes

```car-hunter-lanes
{
  "schedules": {
    "daily": "all",
    "quick": ["DEMO-SP-AUTO"]
  },
  "lanes": [
    {
      "id": "DEMO-SP-AUTO",
      "name": "Demo automatic listings",
      "group": "A",
      "price_target": 65000,
      "max_pages": 1,
      "filters": {
        "state_slug": "sp",
        "city_slug": "sao-paulo",
        "state_label": "São Paulo",
        "year_from": 2018,
        "year_to": 2022,
        "km_max": 80000,
        "price_max": 70000,
        "transmission": "automatic",
        "sellers": ["pf", "loja", "concessionaria"],
        "attributes": [],
        "order": 5,
        "display_per_page": 47,
        "geo": [-23.5505199, -46.6333094, 50]
      },
      "enabled": true,
      "notes": "Synthetic example lane for local development."
    }
  ]
}
```
