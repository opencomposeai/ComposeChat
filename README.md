# ComposeChat
The app where you can speak with any Opencompose Model

## Requirements
- tensorload
- baraloda

Install with : 
```pip
pip install tensorload baraloda
```

## Configs 

1. In **main.py** :
- Change if the app should make fun of you based on your OS.
```python
BE_RUDE = False
```

- Change if the app should run a auto set of questions in **utils/benchmark.pt**
```python
TEST = False
```

2. In **utils/savedModel.py**
- Change the model used (provider: huggingface)
```python
model = "opencompose/compose2"
```

- Change the models preferred file
```python
filename = "compose2-q4_k_m.gguf"
```

