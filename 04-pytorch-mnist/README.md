# A neural network in PyTorch, from a blank file

I wrote a full PyTorch training loop myself: my own Dataset class, a two-layer network, the training and validation loops, and saving and reloading the model. Then I used the same code on a harder dataset. The work is in [notebooks/01_pytorch_mnist.ipynb](notebooks/01_pytorch_mnist.ipynb), with a comment on every line of code.

![Loss and accuracy curves on MNIST](outputs/chart2_mnist_curves.png)

## Results

| Dataset | What it shows | Test accuracy |
|---|---|---|
| MNIST | Handwritten digits | **98.04%** |
| Fashion-MNIST | Clothes, same picture size | **88.88%** (9.2 points lower) |

- The model has 203,530 weights and biases. Training takes about 7 seconds per dataset on a laptop GPU (RTX 4060).
- Autograd gave the same gradients as the formulas I worked out by hand in the [gradient descent lab](../03-gradient-descent-from-scratch).
- The reloaded model gave the same prediction as the original for all 10,000 test pictures.
- Results are the same on every run because all random steps use a fixed seed.

## What I learned

- Every training loop has the same four steps: forward, loss, backward, step.
- On MNIST the validation loss stops improving after about 6 epochs while the training loss keeps falling. That gap is the start of overfitting.
- The network sees each picture as a flat row of pixels, so it can't use shapes. That works for digits but not for clothes, where shirts, pullovers and coats look alike.

![Fashion-MNIST mistakes](outputs/chart4_fashion_mistakes.png)

## Run it yourself

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). A GPU makes it faster but isn't required.

```bash
git clone https://github.com/Chere2016/ml-foundations.git
cd ml-foundations/04-pytorch-mnist
uv sync
```

Open the notebook and run all cells. It downloads both datasets into `data/` the first time.

## Skills used

PyTorch tensors and autograd, custom Dataset and DataLoader, nn.Module, training and validation loops, the Adam optimiser, saving and loading a state_dict, and GPU training.
