import torch
import torch.nn as nn

class Autoencoder(nn.Module):
    def __init__(self, input_size, hidden_sizes):
        super().__init__()

        sizes = [
            input_size,
            *hidden_sizes,
            *hidden_sizes[:-1][::-1],
            input_size
        ]

        layers = []

        for i in range(len(sizes) - 1):
            layers.append(nn.Linear(sizes[i], sizes[i + 1]))

            if i < len(sizes) - 2:
                layers.append(nn.ReLU())

        self.network = nn.Sequential(*layers)

    def forward(self, x):
        return self.network(x)

    def reconstruction_error(self, x):
        reconstructed = self.forward(x)

        return torch.mean(
            (x - reconstructed) ** 2,
            dim=1
        )