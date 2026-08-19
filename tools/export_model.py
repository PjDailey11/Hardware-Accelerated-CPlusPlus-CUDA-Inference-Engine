import torch
import torchvision.models

model = torchvision.models.resnet18(pretrained=True)
model.eval()
dummy_input = torch.randn(1, 3, 224, 224)
torch.onnx.export(model, (dummy_input,), "resnet18.onnx", opset_version=18)
