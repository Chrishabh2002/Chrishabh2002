<a href="https://rishav-kumar-portfolio.vercel.app">
  <img src="./assets/hero.svg" width="100%" alt="Rishav Kumar. AI software engineer, exploring quantum computing. Animated banner: a two-qubit circuit runs behind the name, next to a Bloch sphere whose state vector moves as each line of work appears." />
</a>

<p align="center">
  <a href="https://rishav-kumar-portfolio.vercel.app"><img src="https://img.shields.io/badge/Portfolio-00F5D4?style=for-the-badge" alt="Portfolio" /></a>
  <a href="https://linkedin.com/in/rishav-kumar-983a5b273"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge" alt="LinkedIn" /></a>
  <a href="https://x.com/chrishabh100"><img src="https://img.shields.io/badge/X-000000?style=for-the-badge" alt="X" /></a>
  <a href="https://instagram.com/Chrishabh100"><img src="https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge" alt="Instagram" /></a>
  <a href="mailto:chrishabh100@gmail.com"><img src="https://img.shields.io/badge/Email-0466C8?style=for-the-badge" alt="Email" /></a>
</p>

## About

I'm an AI software engineer at Cyberrant, where I build LLM agents that run and track terminal tasks on Linux, and the APIs around them. I'm also finishing a B.Tech in Computer Science at Galgotias University. In my own time I'm working through quantum computing: Qiskit circuits, variational algorithms, and the places where quantum and machine learning meet.

- **Work:** AI Software Engineer at Cyberrant Limited (London, remote). Software Engineer at MomntumAI.
- **Study:** B.Tech in Computer Science and Engineering, Galgotias University, 2023 to 2027.
- **Interests:** vision-language models, semantic change detection, quantum machine learning.
- **Open to:** research collaborations, open-source AI and hackathons.
- **Off the clock:** space nerd and puzzle solver.
- **Reach me:** chrishabh100@gmail.com

## Quantum computing

<img src="./assets/bell-state.svg" width="100%" alt="Animated walkthrough of preparing a Bell state, shown as Qiskit code, a circuit and a histogram. Step 1, initialize: two qubits in state 00. Step 2, Hadamard on q0: an equal superposition of 00 and 10. Step 3, CNOT: the entangled state 00 plus 11, over root two. Step 4, measure: across 1024 shots the result is 00 or 11, never 01 or 10." />

A classical bit is 0 or 1. A qubit can hold a superposition of both, and measuring it gives a single answer. The circuit above entangles two qubits so that their answers always match:

```python
from qiskit import QuantumCircuit

qc = QuantumCircuit(2)
qc.h(0)           # put q0 into superposition
qc.cx(0, 1)       # entangle q1 with q0
qc.measure_all()  # every shot reads 00 or 11
```

| Area | What I'm working through |
|---|---|
| Qubits and gates | Hadamard, Pauli X/Y/Z and CNOT circuits in Qiskit |
| Superposition | Amplitudes and interference, and where quantum speed-ups come from |
| Entanglement | Bell states and correlated measurements |
| Bloch sphere | Picturing a single-qubit state as a point on a sphere |
| Quantum ML | Variational circuits and hybrid quantum-classical models |
| Algorithms | Grover's search and Deutsch-Jozsa |

## Projects

<p align="center">
  <a href="https://github.com/Chrishabh2002/docvlm-robust"><img src="./assets/projects/docvlm-robust.svg" width="49%" alt="DocVLM-Robust: fine-tunes Qwen2-VL with QLoRA for document VQA, then measures how accuracy holds up under 8 kinds of image corruption. PyTorch, Transformers, PEFT." /></a>
  <a href="https://github.com/Chrishabh2002/Second"><img src="./assets/projects/second-change-detection.svg" width="49%" alt="SECOND change detection: finds where land changed in aerial image pairs, and from what to what. Bi-SRNet-DF lifts SeK from 13.92 to 21.00. PyTorch, ResNet-34, remote sensing." /></a>
  <a href="https://github.com/Chrishabh2002/CompeteAI"><img src="./assets/projects/competeai.svg" width="49%" alt="CompeteAI: paste an Amazon product URL and get the reviews scored, summarized and compared head to head by an LLM pipeline. FastAPI, React, live demo." /></a>
  <a href="https://github.com/Chrishabh2002/AiEvollve-CLI"><img src="./assets/projects/aievollve-cli.svg" width="49%" alt="AiEvollve CLI: a coding agent for the terminal. It plans the task, runs the commands, reads the errors and retries on its own. Python, LLM agents, CLI." /></a>
  <a href="https://github.com/Chrishabh2002/HealthcareAnalyticsDashboard"><img src="./assets/projects/healthcare-analytics.svg" width="49%" alt="Healthcare Analytics: interactive dashboard over 50,000 synthetic patient records, with a Random Forest that predicts disease and risk level. Streamlit, Plotly, scikit-learn." /></a>
  <a href="https://rishav-kumar-portfolio.vercel.app"><img src="./assets/projects/portfolio.svg" width="49%" alt="Portfolio site: experience, projects and a résumé you can explore as an interactive terminal. Built with Next.js, TypeScript and Three.js." /></a>
</p>

Each card opens its repository. CompeteAI also has a [live demo](https://compete-ai-six.vercel.app), and the rest of my work is under [repositories](https://github.com/Chrishabh2002?tab=repositories).

## Tech stack

| Area | Tools |
|---|---|
| Languages | <img src="https://skillicons.dev/icons?i=python,ts,js,cpp,c,java" height="36" alt="Python, TypeScript, JavaScript, C++, C, Java" /> |
| AI and ML | <img src="https://skillicons.dev/icons?i=pytorch,tensorflow,sklearn,opencv" height="36" alt="PyTorch, TensorFlow, scikit-learn, OpenCV" /><br>Hugging Face Transformers, PEFT, Keras, pandas, NumPy |
| Quantum | Qiskit, IBM Quantum, PennyLane |
| Backend and web | <img src="https://skillicons.dev/icons?i=fastapi,flask,django,nodejs,react,nextjs,tailwind,bootstrap,html,css" height="36" alt="FastAPI, Flask, Django, Node.js, React, Next.js, Tailwind CSS, Bootstrap, HTML, CSS" /> |
| Data and cloud | <img src="https://skillicons.dev/icons?i=postgres,mysql,mongodb,aws,azure,gcp" height="36" alt="PostgreSQL, MySQL, MongoDB, AWS, Azure, Google Cloud" /><br>Streamlit, Plotly, Power BI |
| Tools | <img src="https://skillicons.dev/icons?i=git,github,docker,linux,vscode,postman" height="36" alt="Git, GitHub, Docker, Linux, VS Code, Postman" /> |

## GitHub activity

<p align="center">
  <img src="https://raw.githubusercontent.com/Chrishabh2002/Chrishabh2002/output/stats.svg" width="49%" alt="GitHub stats card: commits, pull requests, issues and repositories contributed to" />
  <img src="https://raw.githubusercontent.com/Chrishabh2002/Chrishabh2002/output/top-langs.svg" width="49%" alt="The six languages I use most across my public repositories" />
</p>

<img src="https://raw.githubusercontent.com/Chrishabh2002/Chrishabh2002/output/contributions-3d.svg" width="100%" alt="3D view of my GitHub contribution calendar for the past year, with totals and a language breakdown" />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Chrishabh2002/Chrishabh2002/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Chrishabh2002/Chrishabh2002/output/github-contribution-grid-snake.svg" />
  <img src="https://raw.githubusercontent.com/Chrishabh2002/Chrishabh2002/output/github-contribution-grid-snake-dark.svg" width="100%" alt="A snake moving across my contribution grid, eating the squares" />
</picture>

<sub>A GitHub Action in this repository rebuilds these four graphics every day, so none of them depends on a third-party server.</sub>

## What's next

| Learning now | Next up |
|---|---|
| Quantum computing with Qiskit | Build a quantum ML demo project |
| Advanced neural network architectures | Contribute to open-source AI |
| AI model optimization | Win a hackathon |
| Algorithms and linear algebra | Publish a short research note |

## Get in touch

I'm always up for talking about quantum computing, AI and ML, research and hackathons. Email is the fastest way to reach me: [chrishabh100@gmail.com](mailto:chrishabh100@gmail.com), or connect on [LinkedIn](https://linkedin.com/in/rishav-kumar-983a5b273).

<img src="./assets/footer.svg" width="100%" alt="Turn data into decisions, and questions into qubits." />
