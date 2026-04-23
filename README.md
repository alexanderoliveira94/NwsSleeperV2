# ⏳ NWS Timer

Aplicação desktop em Python que permite agendar o desligamento automático do computador através de um timer simples e intuitivo.

---

## 🚀 Visão Geral

O **NWS Timer** é uma ferramenta leve com interface gráfica que permite definir um tempo (em horas e minutos) para desligar o computador automaticamente.

Ideal para:

* Economizar energia
* Dormir ouvindo música ou assistindo algo
* Automatizar o desligamento do PC

---

## ⚡ Funcionalidades

* ⏱️ Definição de tempo (horas e minutos)
* 🔔 Aviso automático faltando 5 minutos
* ❌ Cancelamento do timer a qualquer momento
* 🔄 Reset rápido dos campos
* 🖥️ Interface simples e intuitiva

---

## 🧑‍💻 Formas de Uso

### 1. Executável (.exe) — Recomendado

👉 Para quem não quer instalar nada

* Baixe o `.exe` na aba **Releases** do GitHub
* Execute o arquivo
* Pronto!

---

### 2. Via Python

#### 📦 Pré-requisitos

* Python 3.8+
* pip

---

## ⚙️ Instalação

Clone o repositório:

```bash id="d9w5x7"
git clone https://github.com/seu-usuario/NWS-Timer.git
cd NWS-Timer
```

Crie um ambiente virtual (opcional):

```bash id="cz4n6f"
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

Instale as dependências:

```bash id="1v6v1m"
pip install customtkinter
```

---

## ▶️ Como Executar

```bash id="3a8qwd"
python main.py
```

---

## 🧠 Como Funciona

1. Selecione:

   * Horas
   * Minutos
2. Clique em **Iniciar**
3. O sistema começará a contagem regressiva
4. Quando faltar 5 minutos, um aviso será exibido
5. Ao finalizar, o computador será desligado automaticamente

---

## ⚠️ Atenção

* O sistema executa o comando de desligamento do Windows:

```bash id="r7h1hp"
shutdown /s /t 1
```

* Certifique-se de salvar seu trabalho antes de iniciar o timer
* Após iniciado, o computador será desligado automaticamente ao final do tempo

---

## 🛠️ Tecnologias Utilizadas

* Python
* CustomTkinter (interface gráfica)

---

## 📁 Estrutura do Projeto

```id="m4k8di"
NWS-Timer/
│
├── main.py          # Aplicação principal
├── icon3.ico        # Ícone (opcional)
└── README.md
```

---

## ❌ Cancelar Desligamento (Manual)

Caso necessário, você pode cancelar o desligamento pelo Windows:

```bash id="4x8m3g"
shutdown -a
```

---

## 🤝 Contribuição

Contribuições são bem-vindas!

Sinta-se à vontade para:

* abrir issues
* sugerir melhorias
* enviar pull requests

---

## 📄 Licença

Uso livre para fins de estudo e desenvolvimento.

Foto do Projeto :

<img width="398" height="433" alt="image" src="https://github.com/user-attachments/assets/63b8d080-1d4b-48f3-a678-b0649bbcd989" />

