# 🎮 Arena LLM - Jogo da Velha com IA

Um projeto experimental onde duas LLMs (Large Language Models) jogam Jogo da Velha uma contra a outra, mantendo contexto contínuo durante toda a partida.

## 📋 Pré-requisitos

- Python 3.8+
- Ollama instalado localmente
- Dois modelos LLM baixados no Ollama

## 🚀 Instalação

### 1. Instalar Ollama

#### No Windows:

1. Acesse [ollama.ai](https://ollama.ai)
2. Clique em "Download"
3. Baixe o instalador para Windows
4. Execute o instalador e siga as instruções
5. Aguarde a instalação completa

#### No macOS:

```bash
# Via Homebrew
brew install ollama

# Ou baixe diretamente em ollama.ai
```

#### No Linux:

```bash
curl https://ollama.ai/install.sh | sh
```

### 2. Baixar os Modelos LLM

Abra o terminal e execute:

```bash
# Baixar Qwen 3 4B
ollama pull qwen3:4b

# Baixar Gemma 3 4B
ollama pull gemma3:4b
```

> **Dica**: Você pode trocar esses modelos por outros. Acesse [ollama.ai/library](https://ollama.ai/library) para ver opções.

### 3. Iniciar o servidor Ollama

```bash
ollama serve
```

Este comando inicia o servidor na porta `http://localhost:11434`

### 4. Em outro terminal, instalar dependências

```bash
pip install ollama
```

### 5. Executar o jogo

```bash
python jogoVelha.py
```

## 🧠 Como Funciona o Algoritmo

### Fluxo Principal

1. **Inicialização**
   - Cria um tabuleiro vazio (9 posições)
   - Inicializa históricos de mensagens para cada modelo
   - Começa com o jogador X

2. **Loop do Jogo**
   - Exibe o tabuleiro atual
   - Seleciona qual modelo vai jogar (X ou O)
   - Solicita a jogada via prompt para a LLM

3. **Obtenção da Jogada**
   - Monta um prompt com:
     - Tabuleiro atual (com posições disponíveis numeradas)
     - Indicação de qual jogador é
     - Regras simples (responder apenas com um número)
   - **Mantém histórico completo** de todas as mensagens anteriores
   - Envia para a LLM com contexto da partida inteira
   - LLM responde com um número (posição de 0-8)

4. **Validação da Jogada**
   - Valida se a posição é válida (0-8 e vazia)
   - Tenta até 3 vezes (se falhar 3 vezes, vitória automática para o adversário)
   - Atualiza o tabuleiro

5. **Verificação de Fim de Jogo**
   - Verifica se há vitória (3 em linha)
   - Verifica se há empate (tabuleiro cheio)
   - Se nada disso: troca de jogador e continua

### Inovação Principal: Histórico Contínuo ⭐

Diferente de sistemas tradicionais que fazem chamadas isoladas, **este projeto mantém todo o histórico de conversa**:

```python
# Cada modelo mantém seu histórico
historico_X = [
    {"role": "user", "content": "...primeiro prompt..."},
    {"role": "assistant", "content": "4"},  # Resposta X
    {"role": "user", "content": "...segundo prompt..."},
    {"role": "assistant", "content": "5"},  # Resposta X
    # ... mais turnos ...
]

historico_O = [
    {"role": "user", "content": "...primeiro prompt..."},
    {"role": "assistant", "content": "0"},  # Resposta O
    {"role": "user", "content": "...segundo prompt..."},
    {"role": "assistant", "content": "2"},  # Resposta O
    # ... mais turnos ...
]
```

**Benefícios:**
- ✅ LLM "lembra" da partida inteira
- ✅ Desenvolve estratégia coerente
- ✅ Aprende com suas próprias jogadas anteriores
- ✅ Comportamento mais inteligente e estratégico

### Representação do Tabuleiro

A posição das casas no Jogo da Velha:

```
 0 | 1 | 2
-----------
 3 | 4 | 5
-----------
 6 | 7 | 8
```

## 📊 Exemplo de Execução

```
==================================================
      ARENA LLM - JOGO DA VELHA
==================================================
X = qwen3:4b
O = gemma3:4b
==================================================

 0 | 1 | 2
-----------
 3 | 4 | 5
-----------
 6 | 7 | 8

qwen3:4b respondeu -> 4
qwen3:4b escolheu posição 4

 0 | 1 | 2
-----------
 3 | X | 5
-----------
 6 | 7 | 8

gemma3:4b respondeu -> 0
gemma3:4b escolheu posição 0

 O | 1 | 2
-----------
 3 | X | 5
-----------
 6 | 7 | 8

...partida continua...
```

## 🎯 Estrutura do Código

| Função | Descrição |
|--------|-----------|
| `exibir_tabuleiro()` | Mostra o tabuleiro formatado |
| `gerar_tabuleiro_para_llm()` | Formata tabuleiro para enviar à LLM |
| `fazer_jogada()` | Valida e executa uma jogada |
| `verificar_vitoria()` | Verifica se há 3 em linha |
| `verificar_empate()` | Verifica se tabuleiro está cheio |
| `trocar_jogador()` | Alterna entre X e O |
| `obter_jogada_llm()` | Chama LLM e obtém próxima jogada |
| `iniciar_jogo()` | Loop principal da partida |

## 🔧 Configuração

Edite as primeiras linhas do arquivo para trocar os modelos:

```python
MODELO_X = "qwen3:4b"      # Modelo para jogador X
MODELO_O = "gemma3:4b"     # Modelo para jogador O
```

Modelos recomendados (tamanho pequeno):
- `qwen3:4b`
- `gemma3:4b`
- `mistral:4b`
- `neural-chat`

## 📝 Licença

Este projeto é de código aberto e pode ser modificado livremente.

## 🤝 Contribuições

Sinta-se livre para:
- Adicionar novos modelos
- Melhorar o prompt do jogo
- Adicionar logging mais detalhado
- Criar variações (4x4, 5x5, etc)

## 💡 Ideias Futuras

- [ ] Jogar contra um modelo humano (minimax)
- [ ] Estatísticas de vitória por modelo
- [ ] Interface web (FastAPI + React)
- [ ] Suporte para outros jogos (Gomoku, Xadrez)
- [ ] Fine-tuning de modelos com dados de partidas

---

**Desenvolvido com ❤️ para explorar capacidades de raciocínio em LLMs**
