# 7. Neural networks

From a single neuron to networks that read images, first by hand and then in PyTorch.

## Key ideas

- **Neuron**: a weighted sum followed by a simple curve. One neuron can only draw a straight boundary.
- **Backpropagation**: the chain rule, applied from the output back to each weight.
- **MLP and DNN**: layers of neurons. More layers allow more complex patterns and need more care.
- **CNN**: slides small filters over an image, so that it uses the same weights everywhere.
- **Autoencoder**: learns to rebuild its input through a narrow layer. Poor rebuilding points to unusual data.
- **Dropout, weight decay and early stopping**: reduce overfitting.

## When to use what

| Situation | Use |
|---|---|
| Tables with a few thousand rows | Try boosted trees first |
| Images | CNN |
| Compression or anomalies without labels | Autoencoder |
| Little training data | Augmentation and a ready-made model |

## Common mistakes

- Forgetting `zero_grad()` or `net.eval()`
- Adding softmax before `CrossEntropyLoss`
- A learning rate that is far too high or low
- Stopping on test data and not on validation data
- Comparing two runs that differ only in the random start

## Labs

| Lab | You will build |
|---|---|
| [01_perceptron_and_backpropagation](01_perceptron_and_backpropagation.ipynb) | A network in NumPy with checked gradients |
| [02_mlp_and_dnn](02_mlp_and_dnn.ipynb) | A PyTorch training loop with early stopping |
| [03_cnn](03_cnn.ipynb) | A CNN tested on shifted digits |
| [04_autoencoder](04_autoencoder.ipynb) | Compression and fault detection |

## Class labs

Longer practice notebooks from classroom teaching, updated for current Python libraries. Labs first taught in R have been rewritten in Python.

| Lab | Topic |
|---|---|
| [01_backpropagation](class_labs/01_backpropagation.ipynb) | Backpropagation with two weights |
| [02_ann_back_orders](class_labs/02_ann_back_orders.ipynb) | A neural network for back orders |
| [03_deep_learning_back_orders](class_labs/03_deep_learning_back_orders.ipynb) | Dropout and batch normalisation |
| [04_autoencoder_anomaly_detection](class_labs/04_autoencoder_anomaly_detection.ipynb) | Find fraud with an autoencoder |

The class labs use Keras (TensorFlow). The other labs in this module use PyTorch.
