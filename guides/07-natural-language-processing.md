# 07. Natural Language Processing in One Picture

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vinit-dev-repo/ai-in-one-picture/blob/main/07-natural-language-processing.ipynb)

Notebook: [`07-natural-language-processing.ipynb`](../07-natural-language-processing.ipynb)

## What this sheet is

Text from counting to attention: tokens, bag of words, TF-IDF, Naive Bayes, embeddings, edit distance, n-gram language models, RNNs, sequence-to-sequence, attention, the transformer, subword tokens, pretrained models, and NER, POS tagging, parsing, ROUGE, negative sampling and LSH.

- **Story world:** Tea Junction, Lena's online tea shop, drowning in reviews and search queries.
- **Before you start:** Sheets 04 and 05.
- **Size:** 11 sections, 11 runnable code cells, 8 diagrams, 8 named mistakes, 3 self-check questions.
- **Good to know:** Uses a made-up set of 20 reviews so every number can be checked by eye. Fine-tuning code with Hugging Face is shown for reading and is not executed.

## How it teaches

Ideas in this sheet follow the same steps, in this order. A small idea may skip a step; none changes the order.

| Step | What you see | Why it is there |
|---|---|---|
| **A request** | Lena asks for something, in a yellow strip | the next idea appears only when the story needs it |
| **In plain words** | the idea with no jargon, usually with an everyday comparison | you can explain it to someone else before seeing any symbol |
| **By hand** | the same idea with numbers small enough for mental arithmetic | the formula that follows is a summary of something you already did |
| **The formula** | the arithmetic rewritten in symbols, every symbol named | notation stops being a barrier |
| **Why this, and the alternatives** | one other method tried or compared, and when it would be better | you learn to choose, not only to apply |
| **The plan, in plain words** | numbered steps before each code cell | you know what the code will do before reading it |
| **Code** | the long way first, then the library shortcut, with a check that they agree | the shortcut is never magic |
| **A diagram or plot** | drawn to answer one stated question | pictures carry structure that prose cannot |
| **A named mistake** | the trap, a memorable name, and the cure | mistakes with names are easier to spot in your own work |
| **Check yourself** | a question with the answer folded away | you find out whether it stuck before moving on |

### What is worked by hand here

A two-review bag of words, Laplace smoothing for one word, capital-city vector arithmetic, a three-sentence bigram model with its perplexity, a one-number RNN, attention as a two-shelf lookup, three byte-pair merges.

## The path through the sheet

Each section opens with a request from Lena. The request is the reason the idea is needed.

| # | Lena asks | Idea it leads to |
|---|---|---|
| 1 | "The computer cannot read. Where do we start?" | Tokens, vocabulary, bag of words, TF-IDF |
| 2 | "Is this review happy or angry?" | Text classification: Naive Bayes, logistic regression |
| 3 | "'Fresh' and 'aromatic' mean nearly the same to me." | Word embeddings and vector spaces |
| 4 | "Customers type 'chia' when they mean 'chai'." | Edit distance |
| 5 | "Guess the next word as they type." | N-gram language models and perplexity |
| 6 | "Word order matters: 'not good' is not 'good'." | RNNs, LSTMs and GRUs |
| 7 | "Translate reviews from Spanish." | Sequence-to-sequence, attention, beam search, BLEU |
| 8 | "What is this transformer everyone uses?" | Self-attention and the transformer block |
| 9 | "Do I have to train it myself?" | Subword tokens, BERT, GPT, T5, fine-tuning |
| 10 | "Translate the agency's jargon." | NER, POS tags, parsing, ROUGE, negative sampling, LSH |

## Sections

1. From text to numbers
2. Happy or angry? Text classification
3. Words as points in space
4. Fixing typos: edit distance
5. Guessing the next word
6. Reading in order: recurrent networks
7. Translation: sequence-to-sequence and attention
8. The transformer
9. Standing on pretrained models
10. The rest of the NLP toolbox
11. Quick reference

## Plans before code

Each code cell is preceded by its steps in everyday language. The plans in this sheet:

- Turn reviews into vectors
- Build Naive Bayes from counts
- Learn embeddings from who sits next to whom
- Measure the distance and suggest a correction
- Count pairs, score a sentence, write some text
- Step an RNN by hand, then over a sentence of vectors
- Attention as a function, then BLEU pieces
- Self-attention over a whole sentence
- Learn subword merges with byte-pair encoding
- Clean, tag, summarise, score, hash

## Diagrams

The diagrams are embedded in the notebook and also stored as SVG files in [`assets/07-nlp/`](../assets/07-nlp/).

| File | Shows | Take-away |
|---|---|---|
| `01-pipeline.svg` | Text to numbers pipeline | Tokenise, look up, vectorise, predict. |
| `02-embed.svg` | Word embedding space | Nearness means similar use. The same step in the same direction means the same relationship. |
| `03-rnn.svg` | Unrolled RNN | Everything the network knows about the sentence so far must fit in h. That is its strength and its limit. |
| `04-beam.svg` | Beam search with a beam of two | A sentence's score is the product of its words' probabilities. Beam search carries several candidates forward so that one early choice does not decide everything. |
| `05-attention.svg` | Attention as a soft lookup | A hard lookup returns one value. Attention returns a blend, weighted by how well each key matches. |
| `06-heat.svg` | Attention weights as a heatmap | Darker means more attention. A bright diagonal shows the two languages keep the same word order here; reordering would bend it. |
| `07-block.svg` | Transformer block | The two shortcuts are residual connections, the same trick that made very deep image networks trainable. |
| `08-families.svg` | Encoder, decoder and encoder-decoder transformers | Today's large language models are decoder-only transformers. |

## Named mistakes

Each is introduced where it bites, and all are collected with their cures in the sheet's quick-reference section.

- The Vanishing Not
- The Unseen Word Zero
- One Vector per Word
- The Impossible Sentence
- The Bottleneck
- Forgetting the Mask
- The Mismatched Tokeniser
- The Overlap Illusion

## How to study it

1. Read the request and the plain-words explanation. Stop and say it back in your own words.
2. Do the hand calculation on paper before reading the worked version.
3. Read the plan, then predict what the code cell will print. Run it and compare.
4. Change one number in the cell and predict the effect before running it again.
5. Answer "Check yourself" without scrolling up. Open the answer only after committing to one.
6. At the end, cover the right-hand column of the named-mistakes table and recall each cure.

## Running it

- **Colab:** use the badge above. Nothing to install.
- **Locally:** `pip install -r requirements.txt`, then open the notebook in Jupyter or VS Code and run all cells from the top.
