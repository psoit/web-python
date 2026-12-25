# Piškvorky

Hra proti počítači na poli 10 × 10. Hráč používá X a začíná. Vyhrává pět značek v řadě.

## Spuštění na počítači

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Nasazení na Render

Vytvořte samostatnou webovou službu a jako kořenový adresář (Root Directory) nastavte `piskvorky`, pokud je složka součástí tohoto repozitáře. Případně nahrajte její obsah do samostatného repozitáře a kořenový adresář nechte prázdný.

- Build Command: `pip install -r requirements.txt`
- Start Command: `streamlit run app.py --server.address 0.0.0.0 --server.port $PORT --server.headless true`
