import torch
import torch.nn as nn


class LSTMAutoEncoder(nn.Module):
    def __init__(self, input_dim: int = 4, hidden_dim: int = 64, latent_dim: int = 16):
        super().__init__()
        self.encoder = nn.LSTM(input_dim, hidden_dim, batch_first=True)
        self.to_latent = nn.Linear(hidden_dim, latent_dim)
        self.from_latent = nn.Linear(latent_dim, hidden_dim)
        self.decoder = nn.LSTM(hidden_dim, input_dim, batch_first=True)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        _, (hidden, _) = self.encoder(x)
        z = torch.relu(self.to_latent(hidden[-1]))
        dec_in = torch.relu(self.from_latent(z)).unsqueeze(1).repeat(1, x.size(1), 1)
        reconstructed, _ = self.decoder(dec_in)
        return reconstructed

    @torch.no_grad()
    def reconstruction_mse(self, x: torch.Tensor) -> torch.Tensor:
        recon = self.forward(x)
        return torch.mean((x - recon) ** 2, dim=(1, 2))
