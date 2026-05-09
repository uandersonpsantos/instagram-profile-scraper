# Instagram Profile Scraper

> 🇧🇷 [Português](#português) | 🇺🇸 [English](#english)

---

## Português

### Sobre o projeto

Script simples em Python que raspa dados públicos de perfis do Instagram **sem usar Selenium, navegador automatizado ou estar logado em nenhuma conta**.

Utiliza a biblioteca `curl_cffi` com impersonação de navegador desktop (Chrome) para fazer requisições diretas à API interna do Instagram, contornando verificações de fingerprint de TLS/HTTP.

### Dados retornados

- Username e nome completo
- Biografia e links externos
- Quantidade de seguidores, seguindo e publicações
- Quantidade de reels, destaques, coleções e mídias salvas
- Status da conta (privada, verificada, conta business, conta profissional, etc.)
- URLs da foto de perfil
- E muito mais

### Instalação

```bash
pip install curl_cffi
```

### Uso

```bash
python main.py
```

Informe o username quando solicitado.

### Aviso Legal

> Este projeto foi desenvolvido **exclusivamente para fins de estudo e aprendizado**.  
> O autor **não se responsabiliza** pelo uso indevido, ilegal ou que viole os [Termos de Uso do Instagram](https://help.instagram.com/581066165581870).  
> Use por sua conta e risco.

---

## English

### About

A simple Python script that scrapes public data from Instagram profiles **without using Selenium, a headless browser, or being logged into any account**.

It uses the `curl_cffi` library with desktop Chrome browser impersonation to make direct requests to Instagram's internal API, bypassing TLS/HTTP fingerprint checks.

### Data returned

- Username and full name
- Biography and external links
- Followers, following and posts count
- Reels, highlights, collections and saved media count
- Account status (private, verified, business account, professional account, etc.)
- Profile picture URLs
- And much more

### Installation

```bash
pip install curl_cffi
```

### Usage

```bash
python main.py
```

Enter the username when prompted.

### Disclaimer

> This project was built **for study and learning purposes only**.  
> The author is **not responsible** for any misuse, illegal use, or use that violates [Instagram's Terms of Use](https://help.instagram.com/581066165581870).  
> Use at your own risk.
