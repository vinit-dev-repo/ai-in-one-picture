# 06. Computer Vision in One Picture

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vinit-dev-repo/ai-in-one-picture/blob/main/06-computer-vision.ipynb)

Notebook: [`06-computer-vision.ipynb`](../06-computer-vision.ipynb)

## What this sheet is

How computers see: images as arrays, convolution, padding and pooling, CNNs, augmentation and transfer learning, the landmark architectures, detection, segmentation, embeddings, vision transformers, and the classic toolkit of colour spaces, thresholds, morphology, edges and affine transforms.

- **Story world:** LeafLens, an app for Hana's plant nursery that has to recognise flowers, read price tags and find pots on a shelf.
- **Before you start:** Sheet 05.
- **Size:** 12 sections, 10 runnable code cells, 7 diagrams, 7 named mistakes, 4 self-check questions.
- **Good to know:** Runs on NumPy, SciPy and scikit-learn and a sample photo that ships with scikit-learn. CNN training code in PyTorch and Keras is shown for reading and is not executed.

## How it teaches

Ideas in this sheet follow the same steps, in this order. A small idea may skip a step; none changes the order.

| Step | What you see | Why it is there |
|---|---|---|
| **A request** | Hana asks for something, in a yellow strip | the next idea appears only when the story needs it |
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

A 3x3 filter slid over a 4x4 image, the output-size formula on four cases, a weight count for a convolution layer, IoU of two boxes, a triplet loss, the patch count of a vision transformer.

## The path through the sheet

Each section opens with a request from Hana. The request is the reason the idea is needed.

| # | Hana asks | Idea it leads to |
|---|---|---|
| 1 | "What does the computer see in a photo?" | Images as arrays: pixels, channels, shapes |
| 2 | "Find the edges of a leaf." | Filters and convolution |
| 3 | "How big is the result, and can it shrink?" | Padding, stride, pooling |
| 4 | "Let it learn its own filters." | The convolutional neural network (CNN) |
| 5 | "I only have 200 photos." | Data augmentation and transfer learning |
| 6 | "Which famous networks should I know?" | LeNet to ResNet to vision transformers |
| 7 | "Find every pot on the shelf." | Detection: boxes, IoU, non-max suppression |
| 8 | "Colour in exactly which pixels are leaf." | Segmentation |
| 9 | "Is this the same plant as that one?" | Embeddings, Siamese networks, triplet loss |
| 10 | "What is new?" | Vision transformers, CLIP, Segment Anything, generators |
| 11 | "What does the script do before the network?" | Colour spaces, thresholds, morphology, Canny, affine, receptive field |

## Sections

1. What the computer sees
2. Filters and convolution
3. Padding, stride and pooling
4. The convolutional neural network
5. Small data: augmentation and transfer learning
6. Networks worth knowing
7. Object detection
8. Segmentation, and the framework code
9. Same or different? Embeddings
10. What is new
11. The classic image toolkit
12. Quick reference

## Plans before code

Each code cell is preceded by its steps in everyday language. The plans in this sheet:

- Take the photo apart
- Slide a filter by hand, then over the photo
- Check the size formula and build pooling
- Do hand-made filters help read price tags?
- Make eight new training images from one
- Measure overlap, then remove duplicate boxes
- Triplet loss, then find the nearest neighbour
- Cut the photo into patches the way a vision transformer does
- Run the toolkit on the flower photo

## Diagrams

The diagrams are embedded in the notebook and also stored as SVG files in [`assets/06-computer-vision/`](../assets/06-computer-vision/).

| File | Shows | Take-away |
|---|---|---|
| `01-pixels.svg` | Image as grids of numbers | Everything in computer vision is arithmetic on these grids. |
| `02-conv.svg` | Convolution worked example | The output is called a feature map: a map of where one particular pattern appears. |
| `03-cnn.svg` | CNN pipeline | Convolution layers extract features; the final dense layer turns them into a decision. |
| `04-residual.svg` | Residual block | This one idea is why networks went from about 20 layers to hundreds. |
| `05-detect.svg` | IoU and non-max suppression | IoU is used twice: to judge predictions against the truth, and inside NMS to spot duplicates. |
| `06-patches.svg` | Vision transformer patches | No convolutions: the network learns which patches matter to each other through attention. |
| `07-morph.svg` | Erosion, dilation and opening on a pixel grid | The stamp here is a 3 by 3 square. Opening is the standard way to clean a mask without changing the size of what remains. |

## Named mistakes

Each is introduced where it bites, and all are collected with their cures in the sheet's quick-reference section.

- Row Before Column
- Convolution That Is Not
- The Shrinking Image
- Counting the Wrong Weights
- The Wrong Recipe
- The Corner Mix-up
- The Blue Leaf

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
