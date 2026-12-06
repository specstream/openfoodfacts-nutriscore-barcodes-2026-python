# Open Food Facts NutriScore Barcodes 2026 Python CLI

Zero dependency Python CLI and starter kit for querying the **openfoodfacts-nutriscore-barcodes-2026** zero PII open dataset (4,180,000+ live records on [SpecStream](https://specstream.ai/data/food-product)).

## Live registry and dataset links

- Live full registry hub (4,180,000+ records): [https://specstream.ai/data/food-product](https://specstream.ai/data/food-product)
- Interactive browser lookup tool: [https://specstream.ai/tools](https://specstream.ai/tools)
- Hugging Face 5,000 row sample: [https://huggingface.co/datasets/SpecStreamAI/openfoodfacts-nutriscore-barcodes-2026](https://huggingface.co/datasets/SpecStreamAI/openfoodfacts-nutriscore-barcodes-2026)
- Kaggle 5,000 row dataset: [https://www.kaggle.com/datasets/specstream/openfoodfacts-nutriscore-barcodes-2026](https://www.kaggle.com/datasets/specstream/openfoodfacts-nutriscore-barcodes-2026)
- Live API and MCP server ($2 free credit, no card required): [https://specstream.ai/signup?src=gh-openfoodfacts-nutriscore-barcodes-2026](https://specstream.ai/signup?src=gh-openfoodfacts-nutriscore-barcodes-2026)

## Usage

```bash
python3 query.py --limit 10
python3 query.py --search "keyword" --limit 20
```

## Live web data via SpecStream MCP

```bash
npx -y @specstream/mcp-server
```

## License

MIT
