# 🤖 VisionAI - Dashboard de Detecção de Objetos

O **VisionAI** é uma aplicação de Visão Computacional de alta performance desenvolvida em Python. O projeto utiliza o algoritmo **YOLOv8** para realizar a detecção, rastreamento e categorização de mais de 80 tipos de objetos em tempo real através da webcam do usuário.

A interface foi construída com **Streamlit** e customizada com um tema **Neon Plasma** para oferecer uma experiência visual moderna e impactante, alinhada a sistemas de monitoramento inteligentes.

---

## 🚀 Principais Funcionalidades

- **Detecção em Tempo Real:** Processamento de frames com baixa latência utilizando modelos YOLOv8 (Nano ou Small).
- **Interface Neon Premium:** Design focado em UX com Glassmorphism e efeitos de brilho gradiente.
- **Controles Dinâmicos:** Ajuste de limiar de confiança (Confidence Threshold) em tempo real.
- **Estatísticas ao Vivo:** Contador dinâmico de objetos detectados na cena.
- **Suporte Multimodal:** Desenvolvido para funcionar perfeitamente em notebooks e desktops com webcam.

---

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python 3.12+
- **IA/ML:** Ultralytics YOLOv8 (Deep Learning)
- **Interface:** Streamlit
- **Processamento de Imagem:** OpenCV
- **Estilização:** CSS3 Customizado (Neon Theme)

---

## 📦 Como Instalar e Rodar

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/carlosdayton/VisionAI.git
   cd VisionAI
   ```

2. **Crie e ative o ambiente virtual:**
   ```powershell
   # No Windows (PowerShell)
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Execute o Dashboard:**
   ```bash
   streamlit run app.py
   ```

---

## 🧠 Detalhes Técnicos para Entrevistas

- **Como funciona o YOLO?** O sistema utiliza uma rede neural convolucional (CNN) que divide a imagem em uma grade e prevê caixas delimitadoras (bounding boxes) e probabilidades de classe simultaneamente.
- **Dataset:** O modelo foi pré-treinado no dataset **COCO** (Common Objects in Context), permitindo o reconhecimento instantâneo de itens como celulares, laptops, pessoas, copos, veículos, entre outros.
- **Inferência:** O projeto foca no processo de *Inference*, que é a etapa onde a IA aplica o conhecimento aprendido no treinamento para novos dados da webcam.

---

## 📄 Licença

Este projeto está sob a licença MIT. Sinta-se à vontade para usar, modificar e distribuir.

---

Desenvolvido por **Carlos Dayton** 🚀
