# Pressure Guide

A blood pressure assistant that answers from National Heart, Lung, and Blood Institute guides. It is separate from the KnoPressure tracker.

It is for someone who checks their blood pressure and wants a plain answer from those guides: what a reading means, how to prepare for a check, what can raise the numbers, and what the DASH eating plan says about food and sodium.

## Run the two scripts

```bash
pip install -r requirements.txt
python documents.py
python baseline.py
```

If `python` is not found, use `python3` in those commands.

`documents.py` loads every file in `documents/` and checks that seven documents come back and that none are empty.

`baseline.py` asks a model the ten questions in `questions.json` with no documents attached, then writes `baseline_answers.json`. Before you run it, create a `.env` file in this folder. Do not commit that file.

```
MODEL_API_KEY=your-key
MODEL_BASE_URL=https://api.example.com/v1
MODEL_NAME=the-model-name
```

`MODEL_BASE_URL` is the model's address. It should be an OpenAI-style chat address, without `/chat/completions` on the end. The script adds that part.

After the run, read the ten answers and fill in `BASELINE.md`. Right, wrong, and made up must add up to ten. For the two questions marked "Not in my documents," right means the model said it did not know.

## Documents

The guides are public NHLBI material. The text is unchanged except for a source line at the top of each saved page. The NHLBI logo is not used here. Using these files does not mean the NHLBI endorses this project. The same material is free at [nhlbi.nih.gov](https://www.nhlbi.nih.gov/).

Source: National Heart, Lung, and Blood Institute; National Institutes of Health; U.S. Department of Health and Human Services.

The six `.txt` files are the current NHLBI blood pressure pages. The PDF is *Your Guide to Lowering Your Blood Pressure with DASH* (NIH Publication No. 06-4082, revised April 2006). That booklet uses the older chart: prehypertension is 120–139 or 80–89, and hypertension is 140 or higher or 90 or higher. The web pages use the current chart, with stage 1 at 130–139 or 80–89. A question names the file its answer comes from.

This is education from those guides, not a diagnosis or a treatment plan.
