# India legal sources

A stateless FastAPI reference finder for Article 14, consumer definitions and public information requests. Ask a question in English or try a fictional example.

```sh
python -m pip install -r requirements.txt
python -m pytest -q
uvicorn app:app --port 8100
```

Open [the interface](http://127.0.0.1:8100) or [API documentation](http://127.0.0.1:8100/docs). POST /ask accepts a JSON object with a question of 3–2,000 characters. It returns a source overview, a request for a material fact or a coverage warning. The standalone [drafting worksheet](draft.html) works offline.

The v1 reference set uses fixed excerpts and links to the [Constitution](https://www.legislative.gov.in/static/uploads/2025/08/7af1daa22d65f9d04c00ae9b9aa5a799.pdf#page=62), [Consumer Protection Act](https://www.indiacode.nic.in/bitstream/123456789/15256/1/a2019-35.pdf#page=6) and [RTI Act](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_26_36_00004_200522_1517807322955&filename=a2005-22.pdf&type=actfile#page=9).

Keyword routing can miss context. The service does not verify amendments continuously, determine individual applicability, calculate deadlines, submit complaints or provide case advice. It keeps no question history and sends nothing to hosted models. Avoid identifiers. Seek qualified help for decisions. The [product plan](docs/PRD.md) describes further corpus review, hybrid retrieval and evaluation goals.
