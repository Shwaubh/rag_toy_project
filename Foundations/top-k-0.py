import torch

t = torch.tensor([0.40, 0.90, 0.10, 0.75])
val, idx = torch.topk(t, k=2)

print(val, idx)