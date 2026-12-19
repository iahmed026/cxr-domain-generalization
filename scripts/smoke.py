"""Synthetic binary classification step for cloud runtime verification."""
import json
from pathlib import Path

import torch
import torchvision

cfg = json.loads((Path(__file__).resolve().parents[1] / "configs/baseline.json").read_text())
torch.manual_seed(cfg["seed"])
device = "cuda" if torch.cuda.is_available() else "cpu"
print(device, torch.__version__, torchvision.__version__)
size = cfg["image_size"]
for name in cfg["models"]:
    model = torchvision.models.get_model(name, weights=None, num_classes=1).to(device)
    optimizer = torch.optim.SGD(model.parameters(), lr=0.001)
    logits = model(torch.randn(2, 3, size, size, device=device)).flatten()
    loss = torch.nn.functional.binary_cross_entropy_with_logits(
        logits, torch.tensor([0., 1.], device=device))
    if not torch.isfinite(loss):
        raise RuntimeError(name)
    loss.backward()
    optimizer.step()
    print(name, "synthetic step passed")
    del model, optimizer, logits, loss
