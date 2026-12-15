
import torch
import torchvision
from torchvision import transforms, datasets
from torch.utils.data import DataLoader,TensorDataset
import numpy as np

def load_fashion(batch_size):
    """加载本地 Fashion-MNIST 数据"""
    path = './data'
    transform = transforms.ToTensor()
    train_dataset = datasets.FashionMNIST(root = path,train = True,transform = transform)
    test_dataset = datasets.FashionMNIST(root = path,train = False,transform = transform)
    train_iter = DataLoader(dataset=train_dataset,batch_size=batch_size,shuffle=True)
    test_iter = DataLoader(dataset=test_dataset,batch_size=batch_size,shuffle=True)
    return train_iter,test_iter

class MySequential(torch.nn.Module):
    def __init__(self,*args):
        super().__init__()
        for idx, module in enumerate(args):
            self.add_module(str(idx),module)
    def forward(self,inputs):
        for module in self._modules.values():
            inputs = module(inputs)
        return inputs